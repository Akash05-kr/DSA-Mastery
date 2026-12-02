import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import {
  OTP_COOKIE_NAME,
  OTP_TTL_SEC,
  createOtpChallengeToken,
  generateSixDigitOtp,
  isSecureRequest,
  maskPhone,
  normalizePhone,
} from "@/lib/auth";

export const runtime = "nodejs";

const RequestOtpSchema = z.object({
  name: z
    .string()
    .trim()
    .min(2, "Please enter your name (at least 2 characters).")
    .max(60, "Name must be 60 characters or fewer."),
  phone: z.string().trim().min(7, "Please enter a valid phone number.").max(25),
});

async function sendViaTwilio(phone: string, otp: string): Promise<boolean> {
  const sid = process.env.TWILIO_ACCOUNT_SID?.trim();
  const token = process.env.TWILIO_AUTH_TOKEN?.trim();
  const from = process.env.TWILIO_FROM_NUMBER?.trim();
  if (!sid || !token || !from) return false;

  const body = new URLSearchParams({
    To: phone,
    From: from,
    Body: `Your DSA Mastery verification code is ${otp}. Valid for 10 minutes.`,
  });

  const auth = Buffer.from(`${sid}:${token}`).toString("base64");
  const res = await fetch(
    `https://api.twilio.com/2010-04-01/Accounts/${sid}/Messages.json`,
    {
      method: "POST",
      headers: {
        Authorization: `Basic ${auth}`,
        "Content-Type": "application/x-www-form-urlencoded",
      },
      body: body.toString(),
    }
  );
  if (!res.ok) {
    const errText = await res.text().catch(() => "");
    throw new Error(`Twilio SMS failed (${res.status}): ${errText.slice(0, 140)}`);
  }
  return true;
}

async function sendViaWebhook(
  phone: string,
  name: string,
  otp: string
): Promise<boolean> {
  const url = process.env.OTP_WEBHOOK_URL?.trim();
  if (!url) return false;

  const secret = process.env.OTP_WEBHOOK_SECRET?.trim();
  const res = await fetch(url, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...(secret ? { Authorization: `Bearer ${secret}` } : {}),
    },
    body: JSON.stringify({
      phone,
      name,
      otp,
      message: `Your DSA Mastery OTP is ${otp} (valid for 10 min).`,
    }),
  });
  if (!res.ok) {
    throw new Error(`OTP webhook returned HTTP ${res.status}`);
  }
  return true;
}

export async function POST(req: NextRequest) {
  let parsed: z.infer<typeof RequestOtpSchema>;
  try {
    const raw = await req.json();
    const res = RequestOtpSchema.safeParse(raw);
    if (!res.success) {
      return NextResponse.json(
        {
          error:
            res.error.issues[0]?.message ||
            "Please enter a valid name and phone number.",
        },
        { status: 400 }
      );
    }
    parsed = res.data;
  } catch {
    return NextResponse.json({ error: "Invalid request JSON." }, { status: 400 });
  }

  const normalizedPhone = normalizePhone(parsed.phone);
  if (!normalizedPhone) {
    return NextResponse.json(
      {
        error:
          "Invalid phone number. Use 10 digits or include country code (e.g. +919876543210).",
      },
      { status: 400 }
    );
  }

  const otp = generateSixDigitOtp();
  const maskedPhone = maskPhone(normalizedPhone);
  const challengeToken = createOtpChallengeToken(
    parsed.name,
    normalizedPhone,
    otp
  );

  let delivery: "sms" | "webhook" | "demo" = "demo";
  let notice: string | undefined;
  try {
    if (await sendViaTwilio(normalizedPhone, otp)) {
      delivery = "sms";
    } else if (await sendViaWebhook(normalizedPhone, parsed.name, otp)) {
      delivery = "webhook";
    } else if (process.env.OTP_DEMO_DISABLED === "true") {
      return NextResponse.json(
        {
          error:
            "SMS OTP provider is not configured on this server (Twilio or OTP_WEBHOOK_URL required).",
        },
        { status: 503 }
      );
    }
  } catch (err) {
    const msg =
      err instanceof Error ? err.message : "Failed to deliver OTP SMS.";
    const isTwilioTrialBlock =
      msg.includes("21608") || /trial|unverified/i.test(msg);

    if (isTwilioTrialBlock && process.env.OTP_DEMO_DISABLED !== "true") {
      delivery = "demo";
      notice =
        "Twilio trial account cannot SMS unverified numbers yet — using instant verification code.";
    } else {
      return NextResponse.json(
        { error: msg },
        { status: 502 }
      );
    }
  }

  const response = NextResponse.json({
    ok: true,
    delivery,
    maskedPhone,
    expiresInSec: OTP_TTL_SEC,
    ...(notice ? { notice } : {}),
    ...(delivery === "demo" ? { demoOtp: otp } : {}),
  });

  response.cookies.set({
    name: OTP_COOKIE_NAME,
    value: challengeToken,
    httpOnly: true,
    sameSite: "lax",
    secure: isSecureRequest(req),
    path: "/",
    maxAge: OTP_TTL_SEC,
  });

  return response;
}

import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import {
  OTP_COOKIE_NAME,
  OTP_MAX_ATTEMPTS,
  SESSION_COOKIE_NAME,
  SESSION_TTL_SEC,
  createSessionToken,
  deriveUserId,
  maskPhone,
  resignOtpChallengeWithAttempts,
  verifyOtpChallengeToken,
  verifyOtpMatch,
} from "@/lib/auth";
import { upsertUserOnLogin } from "@/lib/userStore";

export const runtime = "nodejs";

const VerifySchema = z.object({
  otp: z
    .string()
    .trim()
    .regex(/^\d{6}$/, "Please enter the 6-digit verification code."),
});

export async function POST(req: NextRequest) {
  let parsed: z.infer<typeof VerifySchema>;
  try {
    const raw = await req.json();
    const res = VerifySchema.safeParse(raw);
    if (!res.success) {
      return NextResponse.json(
        { error: res.error.issues[0]?.message || "Enter a valid 6-digit OTP." },
        { status: 400 }
      );
    }
    parsed = res.data;
  } catch {
    return NextResponse.json({ error: "Invalid request body." }, { status: 400 });
  }

  const challengeToken = req.cookies.get(OTP_COOKIE_NAME)?.value;
  const challenge = verifyOtpChallengeToken(challengeToken);
  if (!challenge) {
    return NextResponse.json(
      { error: "OTP expired or not requested. Please request a new code." },
      { status: 400 }
    );
  }

  if (challenge.attempts >= OTP_MAX_ATTEMPTS) {
    const blocked = NextResponse.json(
      { error: "Too many incorrect attempts. Please request a new OTP." },
      { status: 429 }
    );
    blocked.cookies.delete(OTP_COOKIE_NAME);
    return blocked;
  }

  if (!verifyOtpMatch(challenge, parsed.otp)) {
    const nextAttempts = challenge.attempts + 1;
    const remaining = Math.max(0, OTP_MAX_ATTEMPTS - nextAttempts);
    const failed = NextResponse.json(
      {
        error:
          remaining > 0
            ? `Incorrect OTP. ${remaining} attempt${remaining === 1 ? "" : "s"} remaining.`
            : "Too many incorrect attempts. Please request a new OTP.",
      },
      { status: 401 }
    );

    if (remaining === 0) {
      failed.cookies.delete(OTP_COOKIE_NAME);
    } else {
      const remainingSec = Math.max(
        30,
        challenge.exp - Math.floor(Date.now() / 1000)
      );
      failed.cookies.set({
        name: OTP_COOKIE_NAME,
        value: resignOtpChallengeWithAttempts(challenge, nextAttempts),
        httpOnly: true,
        sameSite: "lax",
        secure: process.env.NODE_ENV === "production",
        path: "/",
        maxAge: remainingSec,
      });
    }
    return failed;
  }

  const userId = deriveUserId(challenge.phone);
  const maskedPhone = maskPhone(challenge.phone);
  const verifiedAt = new Date().toISOString();

  const profile = await upsertUserOnLogin({
    userId,
    name: challenge.name,
    phone: challenge.phone,
    maskedPhone,
  });

  const sessionToken = createSessionToken({
    userId,
    name: profile.name,
    phone: challenge.phone,
    maskedPhone,
    verifiedAt,
  });

  const response = NextResponse.json({
    authenticated: true,
    user: {
      userId,
      name: profile.name,
      maskedPhone,
      targetTrack: profile.targetTrack,
      dailyGoal: profile.dailyGoal,
      createdAt: profile.createdAt,
    },
    profile,
  });

  response.cookies.delete(OTP_COOKIE_NAME);
  response.cookies.set({
    name: SESSION_COOKIE_NAME,
    value: sessionToken,
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/",
    maxAge: SESSION_TTL_SEC,
  });

  return response;
}

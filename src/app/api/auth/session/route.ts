import { NextRequest, NextResponse } from "next/server";
import { SESSION_COOKIE_NAME, getSessionFromRequest } from "@/lib/auth";
import { detectStorageBackend, getUserProfile } from "@/lib/userStore";

export const runtime = "nodejs";

export async function GET(req: NextRequest) {
  const storageBackend = detectStorageBackend();
  const smsConfigured = Boolean(
    (process.env.TWILIO_ACCOUNT_SID?.trim() &&
      process.env.TWILIO_AUTH_TOKEN?.trim() &&
      process.env.TWILIO_FROM_NUMBER?.trim()) ||
      process.env.OTP_WEBHOOK_URL?.trim()
  );

  const session = getSessionFromRequest(req);
  if (!session) {
    return NextResponse.json({
      authenticated: false,
      user: null,
      storageBackend,
      otpMode: smsConfigured ? "sms" : "demo",
    });
  }

  const profile = await getUserProfile(session.userId);
  return NextResponse.json({
    authenticated: true,
    user: {
      userId: session.userId,
      name: profile?.name || session.name,
      maskedPhone: session.maskedPhone,
      targetTrack: profile?.targetTrack || "Product / MAANG Prep",
      dailyGoal: profile?.dailyGoal || 3,
      createdAt: profile?.createdAt || session.verifiedAt,
    },
    profile: profile || null,
    storageBackend,
    otpMode: smsConfigured ? "sms" : "demo",
  });
}

export async function DELETE() {
  const res = NextResponse.json({ authenticated: false, user: null });
  res.cookies.delete(SESSION_COOKIE_NAME);
  return res;
}

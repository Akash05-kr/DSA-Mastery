import crypto from "node:crypto";
import type { NextRequest } from "next/server";

export const SESSION_COOKIE_NAME = "dsa_session";
export const OTP_COOKIE_NAME = "dsa_otp_challenge";
export const SESSION_TTL_SEC = 60 * 60 * 24 * 30; // 30 days
export const OTP_TTL_SEC = 60 * 10; // 10 minutes
export const OTP_MAX_ATTEMPTS = 5;

export interface AuthSession {
  userId: string;
  name: string;
  phone: string;
  maskedPhone: string;
  verifiedAt: string;
  exp: number;
}

export interface OtpChallengePayload {
  name: string;
  phone: string;
  otpHash: string;
  attempts: number;
  exp: number;
}

function getAuthSecret(): string {
  const configured = process.env.AUTH_SECRET?.trim();
  if (configured) return configured;
  return crypto
    .createHash("sha256")
    .update(
      `dsa-mastery-fallback:${process.env.VERCEL_PROJECT_ID || process.cwd()}`
    )
    .digest("hex");
}

export function normalizePhone(raw: string): string | null {
  const cleaned = raw.trim().replace(/[\s()-]/g, "");
  if (!cleaned) return null;

  let normalized = cleaned;
  if (!normalized.startsWith("+")) {
    const digitsOnly = normalized.replace(/\D/g, "");
    if (digitsOnly.length === 10) {
      normalized = `+91${digitsOnly}`;
    } else if (digitsOnly.length >= 11 && digitsOnly.length <= 15) {
      normalized = `+${digitsOnly}`;
    } else {
      return null;
    }
  } else {
    const digitsAfterPlus = normalized.slice(1).replace(/\D/g, "");
    normalized = `+${digitsAfterPlus}`;
  }

  if (!/^\+[1-9]\d{7,14}$/.test(normalized)) {
    return null;
  }
  return normalized;
}

export function maskPhone(phone: string): string {
  if (phone.length <= 6) return phone;
  const prefix = phone.slice(0, Math.min(3, phone.length - 4));
  const suffix = phone.slice(-4);
  const stars = "•".repeat(Math.max(4, phone.length - prefix.length - suffix.length));
  return `${prefix} ${stars}${suffix}`;
}

export function deriveUserId(normalizedPhone: string): string {
  return crypto
    .createHash("sha256")
    .update(`phone:${normalizedPhone}`)
    .digest("hex")
    .slice(0, 24);
}

export function generateSixDigitOtp(): string {
  return String(crypto.randomInt(100000, 1000000));
}

export function hashOtp(phone: string, otp: string): string {
  return crypto
    .createHmac("sha256", getAuthSecret())
    .update(`otp:${phone}:${otp.trim()}`)
    .digest("hex");
}

function signPayload(payloadObj: object): string {
  const jsonB64 = Buffer.from(JSON.stringify(payloadObj), "utf8").toString(
    "base64url"
  );
  const sig = crypto
    .createHmac("sha256", getAuthSecret())
    .update(jsonB64)
    .digest("base64url");
  return `${jsonB64}.${sig}`;
}

function verifyToken<T extends { exp: number }>(token: string | undefined): T | null {
  if (!token || !token.includes(".")) return null;
  const parts = token.split(".");
  if (parts.length !== 2) return null;
  const [jsonB64, sigB64] = parts;
  if (!jsonB64 || !sigB64) return null;

  const expectedSig = crypto
    .createHmac("sha256", getAuthSecret())
    .update(jsonB64)
    .digest();

  let actualSig: Buffer;
  try {
    actualSig = Buffer.from(sigB64, "base64url");
  } catch {
    return null;
  }

  if (actualSig.length !== expectedSig.length) return null;
  if (!crypto.timingSafeEqual(actualSig, expectedSig)) return null;

  try {
    const parsed = JSON.parse(
      Buffer.from(jsonB64, "base64url").toString("utf8")
    ) as T;
    if (!parsed || typeof parsed.exp !== "number") return null;
    if (Date.now() > parsed.exp * 1000) return null;
    return parsed;
  } catch {
    return null;
  }
}

export function createOtpChallengeToken(
  name: string,
  phone: string,
  otp: string,
  attempts = 0,
  existingExp?: number
): string {
  const payload: OtpChallengePayload = {
    name,
    phone,
    otpHash: hashOtp(phone, otp),
    attempts,
    exp: existingExp ?? Math.floor(Date.now() / 1000) + OTP_TTL_SEC,
  };
  return signPayload(payload);
}

export function resignOtpChallengeWithAttempts(
  challenge: OtpChallengePayload,
  nextAttempts: number
): string {
  return signPayload({
    ...challenge,
    attempts: nextAttempts,
  });
}

export function verifyOtpChallengeToken(
  token: string | undefined
): OtpChallengePayload | null {
  return verifyToken<OtpChallengePayload>(token);
}

export function verifyOtpMatch(
  challenge: OtpChallengePayload,
  candidateOtp: string
): boolean {
  const expectedHash = Buffer.from(challenge.otpHash, "hex");
  const candidateHash = Buffer.from(
    hashOtp(challenge.phone, candidateOtp),
    "hex"
  );
  if (expectedHash.length !== candidateHash.length) return false;
  return crypto.timingSafeEqual(expectedHash, candidateHash);
}

export function createSessionToken(session: Omit<AuthSession, "exp">): string {
  const full: AuthSession = {
    ...session,
    exp: Math.floor(Date.now() / 1000) + SESSION_TTL_SEC,
  };
  return signPayload(full);
}

export function verifySessionToken(
  token: string | undefined
): AuthSession | null {
  return verifyToken<AuthSession>(token);
}

export function getSessionFromRequest(req: NextRequest): AuthSession | null {
  const token = req.cookies.get(SESSION_COOKIE_NAME)?.value;
  return verifySessionToken(token);
}

export function isSecureRequest(req: NextRequest): boolean {
  const forwardedProto = req.headers.get("x-forwarded-proto");
  if (forwardedProto) {
    return forwardedProto.split(",")[0].trim() === "https";
  }
  return req.nextUrl.protocol === "https:";
}

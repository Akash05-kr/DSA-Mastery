"use client";

import React, { useEffect, useState } from "react";
import {
  ArrowRight,
  CheckCircle2,
  KeyRound,
  Loader2,
  Phone,
  ShieldCheck,
  Sparkles,
  User,
  X,
} from "lucide-react";
import { useProgressStore } from "@/store/progressStore";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

const COUNTRY_CODES = [
  { code: "+91", label: "IN +91" },
  { code: "+1", label: "US/CA +1" },
  { code: "+44", label: "UK +44" },
  { code: "+61", label: "AU +61" },
  { code: "+65", label: "SG +65" },
  { code: "+971", label: "UAE +971" },
];

export function AuthModal() {
  const open = useProgressStore((s) => s.authModalOpen);
  const reason = useProgressStore((s) => s.authPromptReason);
  const closeAuthModal = useProgressStore((s) => s.closeAuthModal);
  const completeAuth = useProgressStore((s) => s.completeAuth);

  const [step, setStep] = useState<"details" | "otp">("details");
  const [name, setName] = useState("");
  const [countryCode, setCountryCode] = useState("+91");
  const [phoneInput, setPhoneInput] = useState("");
  const [otpInput, setOtpInput] = useState("");
  const [maskedPhone, setMaskedPhone] = useState("");
  const [demoOtp, setDemoOtp] = useState<string | null>(null);
  const [deliveryMode, setDeliveryMode] = useState<string>("demo");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!open) {
      setStep("details");
      setOtpInput("");
      setError(null);
      setDemoOtp(null);
    }
  }, [open]);

  if (!open) return null;

  const fullPhone = phoneInput.trim().startsWith("+")
    ? phoneInput.trim()
    : `${countryCode}${phoneInput.replace(/\D/g, "")}`;

  const handleRequestOtp = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setLoading(true);
    try {
      const res = await fetch("/api/auth/request-otp", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: name.trim(),
          phone: fullPhone,
        }),
      });
      const data = await res.json();
      if (!res.ok) {
        setError(data.error || "Could not send OTP.");
        return;
      }
      setMaskedPhone(data.maskedPhone || fullPhone);
      setDeliveryMode(data.delivery || "demo");
      setDemoOtp(data.demoOtp || null);
      setStep("otp");
    } catch {
      setError("Network error while requesting verification code.");
    } finally {
      setLoading(false);
    }
  };

  const handleVerifyOtp = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setLoading(true);
    try {
      const res = await fetch("/api/auth/verify-otp", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ otp: otpInput.trim() }),
      });
      const data = await res.json();
      if (!res.ok) {
        setError(data.error || "Invalid verification code.");
        return;
      }
      await completeAuth({
        user: data.user,
        profile: data.profile || null,
      });
    } catch {
      setError("Network error while verifying OTP.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/65 p-4 backdrop-blur-xs"
      onClick={closeAuthModal}
      role="dialog"
      aria-modal="true"
      aria-label="Sign in with Name, Phone Number and OTP"
    >
      <div
        className="w-full max-w-md rounded-[2px] border-2 border-[var(--border-strong)] bg-[var(--bg-secondary)] shadow-2xl overflow-hidden"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="bg-[#13204a] text-[#f7f0e3] px-5 py-3 flex items-center justify-between border-b border-[var(--border-strong)]">
          <div className="flex items-center gap-2">
            <ShieldCheck className="h-4 w-4 text-[#ff8a1e]" />
            <span className="font-mono text-[11px] uppercase tracking-[0.1em] font-semibold">
              Learner Verification · 1-Step OTP
            </span>
          </div>
          <button
            onClick={closeAuthModal}
            className="p-1 text-[#f7f0e3]/75 hover:text-[#f7f0e3]"
            aria-label="Close login modal"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        <div className="p-6 space-y-5">
          <EyebrowRule
            index={step === "details" ? "01" : "02"}
            label={
              step === "details" ? "Save & Personalize" : "Confirm 6-Digit OTP"
            }
          />

          <div>
            <h2 className="font-display text-3xl font-extrabold uppercase tracking-tight">
              {step === "details"
                ? "Sign in before submitting"
                : `Welcome, ${name.trim() || "Learner"}`}
            </h2>
            <p className="text-xs text-[var(--text-secondary)] mt-1.5 leading-relaxed">
              {reason ||
                "Enter your name and phone number to verify via OTP. Your solved problems, C++ submissions, notes, and revision streak sync automatically."}
            </p>
          </div>

          {error && (
            <div className="rounded-[1px] border border-[var(--brute-border)] bg-[var(--brute-bg)] px-3 py-2 text-xs text-[var(--brute-fg)]">
              {error}
            </div>
          )}

          {step === "details" ? (
            <form onSubmit={handleRequestOtp} className="space-y-4">
              <label className="block space-y-1.5">
                <span className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)] flex items-center gap-1.5">
                  <User className="h-3 w-3 text-[var(--accent)]" />
                  Your Full Name
                </span>
                <input
                  type="text"
                  required
                  minLength={2}
                  maxLength={60}
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  placeholder="e.g. Akash Kumar"
                  className="w-full rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-3 py-2 text-sm text-[var(--text-primary)] focus:border-[var(--accent)] focus:outline-none"
                />
              </label>

              <label className="block space-y-1.5">
                <span className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)] flex items-center gap-1.5">
                  <Phone className="h-3 w-3 text-[var(--accent)]" />
                  Phone Number
                </span>
                <div className="flex gap-2">
                  <select
                    value={countryCode}
                    onChange={(e) => setCountryCode(e.target.value)}
                    aria-label="Country dialing code"
                    className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2 py-2 font-mono text-xs text-[var(--text-primary)]"
                  >
                    {COUNTRY_CODES.map((c) => (
                      <option key={c.code} value={c.code}>
                        {c.label}
                      </option>
                    ))}
                  </select>
                  <input
                    type="tel"
                    required
                    value={phoneInput}
                    onChange={(e) => setPhoneInput(e.target.value)}
                    placeholder="9876543210"
                    className="flex-1 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-3 py-2 font-mono text-sm text-[var(--text-primary)] focus:border-[var(--accent)] focus:outline-none"
                  />
                </div>
              </label>

              <button
                type="submit"
                disabled={loading || name.trim().length < 2 || phoneInput.trim().length < 7}
                className="ananta-btn w-full justify-center py-2.5 disabled:opacity-45"
              >
                {loading ? (
                  <Loader2 className="h-3.5 w-3.5 animate-spin" />
                ) : (
                  <KeyRound className="h-3.5 w-3.5" />
                )}
                <span>Send 6-Digit OTP</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </button>
            </form>
          ) : (
            <form onSubmit={handleVerifyOtp} className="space-y-4">
              <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-3 py-2.5 text-xs flex items-center justify-between">
                <span>
                  OTP sent to <strong className="font-mono">{maskedPhone}</strong>
                </span>
                <button
                  type="button"
                  onClick={() => {
                    setStep("details");
                    setOtpInput("");
                    setError(null);
                  }}
                  className="ananta-link text-[10px]"
                >
                  Edit
                </button>
              </div>

              {demoOtp && deliveryMode === "demo" && (
                <div className="rounded-[1px] border border-[var(--better-border)] bg-[var(--better-bg)] px-3 py-2.5 text-xs space-y-1.5">
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-mono text-[10px] uppercase tracking-wider font-bold text-[var(--better-fg)] flex items-center gap-1">
                      <Sparkles className="h-3 w-3" />
                      Instant Verification Code
                    </span>
                    <button
                      type="button"
                      onClick={() => setOtpInput(demoOtp)}
                      className="rounded-[1px] border border-[var(--better-border)] bg-[var(--bg-primary)] px-2 py-0.5 font-mono text-[10px] uppercase font-semibold hover:border-[var(--accent)]"
                    >
                      Auto-fill {demoOtp}
                    </button>
                  </div>
                  <p className="text-[11px] text-[var(--text-secondary)]">
                    Code: <strong className="font-mono text-sm text-[var(--text-primary)]">{demoOtp}</strong>{" "}
                    (SMS gateway optional via Twilio/Webhook env vars).
                  </p>
                </div>
              )}

              <label className="block space-y-1.5">
                <span className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)]">
                  Enter 6-Digit OTP
                </span>
                <input
                  type="text"
                  inputMode="numeric"
                  pattern="\d{6}"
                  maxLength={6}
                  required
                  value={otpInput}
                  onChange={(e) =>
                    setOtpInput(e.target.value.replace(/\D/g, "").slice(0, 6))
                  }
                  placeholder="••••••"
                  className="w-full rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-3 py-2.5 font-mono text-center text-xl tracking-[0.4em] text-[var(--text-primary)] focus:border-[var(--accent)] focus:outline-none"
                />
              </label>

              <div className="flex items-center gap-2">
                <button
                  type="submit"
                  disabled={loading || otpInput.length !== 6}
                  className="ananta-btn flex-1 justify-center py-2.5 disabled:opacity-45"
                >
                  {loading ? (
                    <Loader2 className="h-3.5 w-3.5 animate-spin" />
                  ) : (
                    <CheckCircle2 className="h-3.5 w-3.5" />
                  )}
                  <span>Verify &amp; Continue</span>
                </button>
                <button
                  type="button"
                  onClick={handleRequestOtp}
                  disabled={loading}
                  className="ananta-btn-outline py-2.5 px-3 text-[11px]"
                >
                  Resend
                </button>
              </div>
            </form>
          )}
        </div>
      </div>
    </div>
  );
}

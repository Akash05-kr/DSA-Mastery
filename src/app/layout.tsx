import type { Metadata } from "next";
import { Barlow_Condensed, DM_Mono, Newsreader } from "next/font/google";
import "./globals.css";
import { getInventory, getTopics } from "@/lib/content";
import { AppShell } from "@/components/layout/AppShell";

const barlowCondensed = Barlow_Condensed({
  subsets: ["latin"],
  weight: ["600", "700", "800"],
  variable: "--font-display",
  display: "swap",
});

const newsreader = Newsreader({
  subsets: ["latin"],
  weight: ["400", "500", "600"],
  style: ["normal", "italic"],
  variable: "--font-serif",
  display: "swap",
});

const dmMono = DM_Mono({
  subsets: ["latin"],
  weight: ["400", "500"],
  variable: "--font-mono",
  display: "swap",
});

export const metadata: Metadata = {
  title: "DSA Mastery – A2Z Interview Preparation",
  description:
    "Interactive Striver A2Z DSA learning broadsheet with 432 verified C++17 lessons, step-by-step dry runs, AI Socratic coach, and spaced repetition.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  const topics = getTopics();
  const inventory = getInventory();

  return (
    <html
      lang="en"
      className={`${barlowCondensed.variable} ${newsreader.variable} ${dmMono.variable}`}
      suppressHydrationWarning
    >
      <body className="antialiased">
        <AppShell topics={topics} inventory={inventory}>
          {children}
        </AppShell>
      </body>
    </html>
  );
}

"use client";

import React, { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  BookOpen,
  Bookmark,
  Brain,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  FileSpreadsheet,
  Flame,
  LayoutDashboard,
  Layers,
  LogIn,
  LogOut,
  Menu,
  Moon,
  PanelLeftClose,
  PanelLeftOpen,
  Play,
  RotateCcw,
  Search,
  Settings,
  ShieldCheck,
  Sun,
  Terminal,
  User,
  X,
} from "lucide-react";
import type { InventoryEntry, TopicMeta } from "@/types/dsa";
import { useProgressStore } from "@/store/progressStore";
import { GlobalSearchModal } from "./GlobalSearchModal";
import { AuthModal } from "@/components/auth/AuthModal";

interface AppShellProps {
  children: React.ReactNode;
  topics: TopicMeta[];
  inventory: InventoryEntry[];
}

export function AppShell({ children, topics, inventory }: AppShellProps) {
  const pathname = usePathname();
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [userMenuOpen, setUserMenuOpen] = useState(false);
  const [expandedTopics, setExpandedTopics] = useState<Record<string, boolean>>({});
  const [mounted, setMounted] = useState(false);

  const theme = useProgressStore((s) => s.theme);
  const toggleTheme = useProgressStore((s) => s.toggleTheme);
  const problemsProgress = useProgressStore((s) => s.problems);
  const distractionFree = useProgressStore((s) => s.distractionFree);
  const user = useProgressStore((s) => s.user);
  const syncStatus = useProgressStore((s) => s.syncStatus);
  const targetTrack = useProgressStore((s) => s.targetTrack);
  const dailyGoal = useProgressStore((s) => s.dailyGoal);
  const fetchSession = useProgressStore((s) => s.fetchSession);
  const openAuthModal = useProgressStore((s) => s.openAuthModal);
  const signOut = useProgressStore((s) => s.signOut);

  useEffect(() => {
    setMounted(true);
    fetchSession();
  }, [fetchSession]);

  useEffect(() => {
    const root = document.documentElement;
    if (theme === "dark") {
      root.classList.add("dark");
    } else {
      root.classList.remove("dark");
    }
  }, [theme]);

  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setSearchOpen((prev) => !prev);
      }
    };
    window.addEventListener("keydown", handler);
    return () => window.removeEventListener("keydown", handler);
  }, []);

  useEffect(() => {
    const match = pathname.match(/^\/(?:problems|topics)\/([^/]+)/);
    if (match?.[1]) {
      setExpandedTopics((prev) => ({ ...prev, [match[1]]: true }));
    }
  }, [pathname]);

  const inventoryByTopic = useMemo(() => {
    const map: Record<string, InventoryEntry[]> = {};
    for (const t of topics) map[t.slug] = [];
    for (const item of inventory) {
      if (!map[item.topicSlug]) map[item.topicSlug] = [];
      map[item.topicSlug].push(item);
    }
    return map;
  }, [topics, inventory]);

  const solvedCount = useMemo(() => {
    if (!mounted) return 0;
    return Object.values(problemsProgress).filter(
      (p) => p.status === "solved" || p.status === "mastered"
    ).length;
  }, [mounted, problemsProgress]);

  const totalPct = inventory.length
    ? Math.round((solvedCount / inventory.length) * 100)
    : 0;

  const navItems = [
    { href: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
    { href: "/sheet", label: "Complete Sheet", icon: FileSpreadsheet },
    { href: "/patterns", label: "Pattern Library", icon: Layers },
    { href: "/visualizers", label: "Visualizers", icon: Play },
    { href: "/revision", label: "Revision & Cards", icon: Flame },
    { href: "/playground", label: "C++17 Sandbox", icon: Terminal },
    { href: "/interview", label: "Interview Mode", icon: Brain },
    { href: "/bookmarks", label: "Bookmarks", icon: Bookmark },
    { href: "/cheatsheets", label: "STL Reference", icon: BookOpen },
    { href: "/coverage", label: "Coverage & Logs", icon: ShieldCheck },
    { href: "/settings", label: "Settings", icon: Settings },
  ];

  const toggleTopic = (slug: string) => {
    setExpandedTopics((prev) => ({ ...prev, [slug]: !prev[slug] }));
  };

  const SidebarContent = (
    <div className="flex h-full flex-col bg-[var(--bg-secondary)]">
      <div className="p-2.5 space-y-0.5 border-b border-[var(--border-subtle)]">
        {navItems.map((item) => {
          const Icon = item.icon;
          const active =
            pathname === item.href ||
            (item.href !== "/dashboard" && pathname.startsWith(item.href + "/"));
          return (
            <Link
              key={item.href}
              href={item.href}
              onClick={() => setMobileMenuOpen(false)}
              className={`flex items-center gap-2.5 px-2.5 py-1.5 font-mono text-[11px] uppercase tracking-[0.06em] transition-colors rounded-[1px] ${
                active
                  ? "bg-[var(--bg-primary)] text-[var(--optimal-fg)] font-semibold border-l-2 border-[var(--accent)]"
                  : "text-[var(--text-secondary)] hover:bg-[var(--bg-tertiary)]/70 hover:text-[var(--text-primary)]"
              }`}
            >
              <Icon className="h-3.5 w-3.5 shrink-0" />
              <span className="truncate">{item.label}</span>
            </Link>
          );
        })}
      </div>

      <div className="px-3 pt-3 pb-1.5 flex items-center justify-between border-b border-[var(--border-subtle)]">
        <span className="font-mono text-[10px] font-medium uppercase tracking-[0.1em] text-[var(--text-muted)]">
          Syllabus Index ({topics.length})
        </span>
        <span className="font-mono text-[10px] text-[var(--saffron-text)]">
          {inventory.length} Entries
        </span>
      </div>

      <div className="flex-1 overflow-y-auto px-2 py-2 space-y-0.5">
        {topics.map((topic, idx) => {
          const items = inventoryByTopic[topic.slug] || [];
          const topicSolved = mounted
            ? items.filter((e) => {
                const st = problemsProgress[e.id]?.status;
                return st === "solved" || st === "mastered";
              }).length
            : 0;
          const pct = items.length
            ? Math.round((topicSolved / items.length) * 100)
            : 0;
          const isExpanded = Boolean(expandedTopics[topic.slug]);
          const isTopicActive =
            pathname.startsWith(`/topics/${topic.slug}`) ||
            pathname.startsWith(`/problems/${topic.slug}/`);

          return (
            <div key={topic.slug}>
              <div
                className={`flex items-center justify-between px-1.5 py-1.5 text-xs transition-colors rounded-[1px] ${
                  isTopicActive
                    ? "bg-[var(--bg-primary)] text-[var(--text-primary)] font-semibold border-l-2 border-[var(--accent)]"
                    : "text-[var(--text-secondary)] hover:bg-[var(--bg-tertiary)]/60 hover:text-[var(--text-primary)]"
                }`}
              >
                <button
                  onClick={() => toggleTopic(topic.slug)}
                  className="p-0.5 mr-1 hover:text-[var(--accent)]"
                  aria-label={`Toggle ${topic.name}`}
                >
                  {isExpanded ? (
                    <ChevronDown className="h-3.5 w-3.5" />
                  ) : (
                    <ChevronRight className="h-3.5 w-3.5" />
                  )}
                </button>
                <span className="font-mono text-[10px] text-[var(--saffron-text)] mr-1.5 shrink-0">
                  {String(idx + 1).padStart(2, "0")}
                </span>
                <Link
                  href={`/topics/${topic.slug}`}
                  onClick={() => setMobileMenuOpen(false)}
                  className="flex-1 truncate text-left font-serif text-[13px]"
                >
                  {topic.name}
                </Link>
                <span className="ml-1.5 shrink-0 font-mono text-[10px] text-[var(--text-muted)]">
                  {items.length}·{pct}%
                </span>
              </div>

              {isExpanded && (
                <div className="ml-4 mt-0.5 mb-1 space-y-0.5 border-l border-[var(--border-strong)] pl-2">
                  {items.map((item) => {
                    const href = `/problems/${item.topicSlug}/${item.slug}`;
                    const active = pathname === href;
                    const pState = mounted ? problemsProgress[item.id] : undefined;
                    const isSolved =
                      pState?.status === "solved" ||
                      pState?.status === "mastered";
                    return (
                      <Link
                        key={item.id}
                        href={href}
                        onClick={() => setMobileMenuOpen(false)}
                        className={`flex items-center gap-1.5 px-2 py-1 text-[11px] transition-colors rounded-[1px] ${
                          active
                            ? "bg-[var(--accent-soft)] text-[var(--saffron-text)] font-semibold"
                            : "text-[var(--text-secondary)] hover:bg-[var(--bg-tertiary)]/60 hover:text-[var(--text-primary)]"
                        }`}
                      >
                        {isSolved ? (
                          <CheckCircle2 className="h-3 w-3 shrink-0 text-[var(--optimal-fg)]" />
                        ) : (
                          <span
                            className={`h-1.5 w-1.5 shrink-0 ${
                              item.contentStatus !== "pending"
                                ? "bg-[var(--accent)]"
                                : "bg-[var(--border-strong)]"
                            }`}
                          />
                        )}
                        <span className="font-mono text-[10px] text-[var(--text-muted)]">
                          {item.id}
                        </span>
                        <span className="truncate font-serif text-xs">
                          {item.title}
                        </span>
                      </Link>
                    );
                  })}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );

  return (
    <div className="min-h-screen flex flex-col bg-[var(--bg-primary)] text-[var(--text-primary)]">
      {/* Ananta Editorial Header Bar */}
      {!distractionFree && (
        <header className="sticky top-0 z-30 h-14 border-b border-[var(--border-strong)] bg-[var(--bg-primary)]/95 backdrop-blur-sm px-3 lg:px-6 flex items-center justify-between gap-3">
          <div className="flex items-center gap-2.5 shrink-0">
            <button
              onClick={() => setMobileMenuOpen(true)}
              className="lg:hidden border border-[var(--border-strong)] px-2 py-1 font-mono text-[11px] uppercase tracking-wider text-[var(--text-primary)] hover:bg-[var(--bg-secondary)] shrink-0"
              aria-label="Open navigation menu"
            >
              <Menu className="h-4 w-4 inline mr-1" />
              <span className="hidden sm:inline">Menu</span>
            </button>
            <button
              onClick={() => setSidebarOpen((s) => !s)}
              className="hidden lg:inline-flex border border-[var(--border-subtle)] p-1.5 text-[var(--text-secondary)] hover:border-[var(--border-strong)] hover:text-[var(--text-primary)] rounded-[1px] shrink-0"
              aria-label="Toggle syllabus sidebar"
              title="Toggle sidebar"
            >
              {sidebarOpen ? (
                <PanelLeftClose className="h-4 w-4" />
              ) : (
                <PanelLeftOpen className="h-4 w-4" />
              )}
            </button>

            <Link
              href="/dashboard"
              className="flex items-center gap-2.5 shrink-0 group"
            >
              <span className="font-display text-xl sm:text-[26px] font-extrabold uppercase tracking-[-0.03em] leading-none whitespace-nowrap text-[var(--text-primary)] group-hover:text-[var(--accent-ink)] transition-colors">
                DSA MASTERY
              </span>
              <span className="hidden xl:inline-block shrink-0 whitespace-nowrap -rotate-2 bg-[var(--accent)] px-1.5 py-0.5 font-mono text-[10px] font-medium uppercase tracking-wider text-[#16181d]">
                A2Z · C++17
              </span>
            </Link>
          </div>

          {/* Search trigger */}
          <button
            onClick={() => setSearchOpen(true)}
            className="flex-1 min-w-0 max-w-md flex items-center justify-between gap-2 border border-[var(--border-strong)] bg-[var(--bg-elevated)] px-3 py-1.5 font-mono text-[11px] text-[var(--text-muted)] hover:border-[var(--text-primary)] transition-colors rounded-[1px]"
          >
            <span className="flex items-center gap-2 min-w-0 truncate">
              <Search className="h-3.5 w-3.5 shrink-0 text-[var(--text-secondary)]" />
              <span className="truncate uppercase tracking-wider">
                Search 432 entries, patterns, STL...
              </span>
            </span>
            <kbd className="hidden sm:inline-block shrink-0 border border-[var(--border-subtle)] bg-[var(--bg-secondary)] px-1.5 py-0.5 font-mono text-[10px] text-[var(--text-primary)]">
              CTRL+K
            </kbd>
          </button>

          {/* Header actions */}
          <div className="flex items-center gap-2 shrink-0">
            <Link
              href="/revision"
              className="hidden md:inline-flex ananta-btn-outline px-2.5 py-1.5 text-[11px]"
              title="Quick Revision Mode"
            >
              <RotateCcw className="h-3 w-3" />
              <span>Revise</span>
            </Link>

            <div
              className="hidden sm:flex items-center gap-1.5 border border-[var(--border-subtle)] bg-[var(--bg-secondary)] px-2.5 py-1.5 font-mono text-[11px]"
              title="Personal solved progress"
            >
              <span className="h-2 w-2 bg-[var(--optimal-fg)]" />
              <span className="font-semibold">
                {solvedCount}/{inventory.length}
              </span>
              <span className="text-[var(--text-muted)]">({totalPct}%)</span>
            </div>

            <button
              onClick={toggleTheme}
              className="ananta-btn-outline px-2 py-1.5"
              aria-label="Toggle color theme"
              title={
                mounted && theme === "dark"
                  ? "Switch to Warm Paper Edition"
                  : "Switch to Midnight Navy Edition"
              }
            >
              {mounted && theme === "dark" ? (
                <Sun className="h-3.5 w-3.5 text-[var(--accent)]" />
              ) : (
                <Moon className="h-3.5 w-3.5" />
              )}
            </button>

            <Link
              href="/interview"
              className="hidden xl:inline-flex ananta-btn px-3 py-1.5 text-[11px]"
            >
              Practice
            </Link>

            {mounted && user ? (
              <div className="relative">
                <button
                  onClick={() => setUserMenuOpen((o) => !o)}
                  className="inline-flex items-center gap-1.5 border border-[var(--border-strong)] bg-[var(--bg-secondary)] px-2.5 py-1 text-xs hover:border-[var(--accent)] rounded-[1px]"
                  title={`${user.name} (${user.maskedPhone})`}
                >
                  <span className="h-5 w-5 inline-flex items-center justify-center bg-[#13204a] text-[#f7f0e3] font-mono text-[10px] font-bold">
                    {user.name
                      .split(/\s+/)
                      .slice(0, 2)
                      .map((w) => w[0]?.toUpperCase() || "")
                      .join("")}
                  </span>
                  <span className="hidden sm:inline font-mono text-[11px] font-semibold max-w-[96px] truncate">
                    {user.name.split(/\s+/)[0]}
                  </span>
                </button>

                {userMenuOpen && (
                  <div
                    className="absolute right-0 mt-1.5 w-60 rounded-[2px] border-2 border-[var(--border-strong)] bg-[var(--bg-secondary)] shadow-xl p-3 space-y-2.5 z-50 text-xs"
                    onMouseLeave={() => setUserMenuOpen(false)}
                  >
                    <div className="border-b border-[var(--border-subtle)] pb-2 space-y-0.5">
                      <div className="font-display text-base font-bold uppercase tracking-tight truncate">
                        {user.name}
                      </div>
                      <div className="font-mono text-[10px] text-[var(--text-muted)]">
                        {user.maskedPhone} ·{" "}
                        <span className="text-[var(--optimal-fg)] uppercase">
                          {syncStatus === "syncing" ? "Syncing..." : "Saved"}
                        </span>
                      </div>
                      <div className="font-mono text-[10px] text-[var(--saffron-text)]">
                        {targetTrack} · {dailyGoal}/day goal
                      </div>
                    </div>
                    <div className="space-y-1">
                      <Link
                        href="/settings"
                        onClick={() => setUserMenuOpen(false)}
                        className="flex items-center gap-2 px-2 py-1.5 hover:bg-[var(--bg-primary)] rounded-[1px]"
                      >
                        <User className="h-3.5 w-3.5 text-[var(--accent)]" />
                        <span>Profile &amp; Goals</span>
                      </Link>
                      <button
                        onClick={() => {
                          setUserMenuOpen(false);
                          signOut();
                        }}
                        className="w-full flex items-center gap-2 px-2 py-1.5 hover:bg-[var(--brute-bg)] text-[var(--brute-fg)] rounded-[1px] text-left"
                      >
                        <LogOut className="h-3.5 w-3.5" />
                        <span>Sign Out</span>
                      </button>
                    </div>
                  </div>
                )}
              </div>
            ) : (
              <button
                onClick={() =>
                  openAuthModal(
                    "Sign in once with your Name, Phone & OTP to sync your solved problems, submissions, and personalized dashboard."
                  )
                }
                className="ananta-btn-outline px-2.5 py-1.5 text-[11px]"
              >
                <LogIn className="h-3 w-3 text-[var(--accent)]" />
                <span>Sign In</span>
              </button>
            )}
          </div>
        </header>
      )}

      {/* Body layout */}
      <div className="flex flex-1 min-h-0">
        {sidebarOpen && !distractionFree && (
          <aside className="hidden lg:block w-72 shrink-0 border-r border-[var(--border-strong)] sticky top-14 h-[calc(100vh-3.5rem)] overflow-hidden">
            {SidebarContent}
          </aside>
        )}

        {mobileMenuOpen && (
          <div className="fixed inset-0 z-50 lg:hidden flex">
            <div
              className="fixed inset-0 bg-black/60"
              onClick={() => setMobileMenuOpen(false)}
            />
            <div className="relative z-10 w-80 max-w-[85vw] h-full border-r border-[var(--border-strong)] bg-[var(--bg-secondary)] flex flex-col">
              <div className="flex items-center justify-between px-4 py-3 border-b border-[var(--border-strong)]">
                <span className="font-display text-lg font-extrabold uppercase tracking-tight">
                  DSA MASTERY SYLLABUS
                </span>
                <button
                  onClick={() => setMobileMenuOpen(false)}
                  className="border border-[var(--border-strong)] p-1 hover:bg-[var(--bg-tertiary)]"
                  aria-label="Close navigation menu"
                >
                  <X className="h-4 w-4" />
                </button>
              </div>
              <div className="flex-1 overflow-hidden">{SidebarContent}</div>
            </div>
          </div>
        )}

        <main className="flex-1 min-w-0">{children}</main>
      </div>

      <GlobalSearchModal
        open={searchOpen}
        onClose={() => setSearchOpen(false)}
        inventory={inventory}
      />

      <AuthModal />
    </div>
  );
}

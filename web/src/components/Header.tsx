import { ShieldCheck, ExternalLink, Activity, PieChart, ListOrdered, Shield } from 'lucide-react';
import type { TabId } from '../types';

interface HeaderProps {
  activeTab: TabId;
  onTabChange: (tab: TabId) => void;
  asOfDate: string;
  verifiedDays: number;
  totalDays: number;
}

const TABS: { id: TabId; label: string; icon: typeof Activity }[] = [
  { id: 'overview', label: 'Overview', icon: Activity },
  { id: 'holdings', label: 'Holdings', icon: PieChart },
  { id: 'activity', label: 'Activity', icon: ListOrdered },
  { id: 'audit', label: 'Audit & Verify', icon: Shield },
];

export function Header({
  activeTab,
  onTabChange,
  asOfDate,
  verifiedDays,
  totalDays,
}: HeaderProps) {
  const isVerified = totalDays > 0 && verifiedDays === totalDays;

  return (
    <header className="sticky top-0 z-30 border-b border-[#d0d7de] bg-[#f6f8fa]">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col gap-3 py-4 sm:flex-row sm:items-center sm:justify-between">
          <div className="flex flex-wrap items-center gap-3">
            <div className="flex items-center gap-2.5">
              <div className="flex h-9 w-9 items-center justify-center rounded-md border border-[#d0d7de] bg-white">
                <span className="font-mono text-sm font-bold text-[#1f2328]">NF</span>
              </div>
              <div>
                <h1 className="text-lg font-semibold tracking-tight text-[#1f2328]">
                  neo-fund{' '}
                  <span className="font-normal text-[#656d76]">/ Public Track Record</span>
                </h1>
                <p className="text-xs text-[#656d76]">
                  Unitized Vietnamese Equities Portfolio • 40:60 Core / Satellite
                </p>
              </div>
            </div>

            <button
              onClick={() => onTabChange('audit')}
              title="View SHA-256 hash-chain audit details"
              className={`inline-flex items-center gap-1.5 rounded-full border px-2.5 py-0.5 text-xs font-medium transition ${
                isVerified
                  ? 'border-[#1a7f37]/30 bg-[#dafbe1] text-[#1a7f37] hover:bg-[#aceebb]/60'
                  : 'border-[#9a6700]/30 bg-[#fff8c5] text-[#9a6700] hover:bg-[#fae17d]/60'
              }`}
            >
              <ShieldCheck className="h-3.5 w-3.5" />
              {isVerified ? `Verified (${verifiedDays}/${totalDays})` : 'Unverified'}
            </button>
          </div>

          <div className="flex flex-wrap items-center gap-2 text-xs text-[#656d76]">
            <span className="rounded-md border border-[#d0d7de] bg-white px-2.5 py-1 font-mono text-[#1f2328]">
              As of {asOfDate || '—'}
            </span>
            <a
              href="https://github.com/quentin-pham1248/neo-fund"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-1.5 rounded-md border border-[#d0d7de] bg-white px-2.5 py-1 font-medium text-[#1f2328] transition hover:bg-[#f3f4f6]"
            >
              GitHub
              <ExternalLink className="h-3 w-3 text-[#656d76]" />
            </a>
          </div>
        </div>

        <nav className="-mb-px flex gap-1 overflow-x-auto" aria-label="Dashboard tabs">
          {TABS.map((tab) => {
            const Icon = tab.icon;
            const active = activeTab === tab.id;
            return (
              <button
                key={tab.id}
                onClick={() => onTabChange(tab.id)}
                className={`inline-flex shrink-0 items-center gap-2 border-b-2 px-3 py-2 text-sm font-medium transition ${
                  active
                    ? 'border-[#fd8c73] text-[#1f2328]'
                    : 'border-transparent text-[#656d76] hover:border-[#d0d7de] hover:text-[#1f2328]'
                }`}
              >
                <Icon className={`h-4 w-4 ${active ? 'text-[#1f2328]' : 'text-[#656d76]'}`} />
                {tab.label}
              </button>
            );
          })}
        </nav>
      </div>
    </header>
  );
}

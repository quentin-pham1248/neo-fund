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
    <header className="sticky top-0 z-30 border-b border-slate-800/80 bg-slate-950/90 backdrop-blur-md">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col gap-3 py-4 sm:flex-row sm:items-center sm:justify-between">
          <div className="flex flex-wrap items-center gap-3">
            <div className="flex items-center gap-2.5">
              <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-emerald-500/15 ring-1 ring-emerald-500/40">
                <span className="font-mono text-sm font-bold text-emerald-400">NF</span>
              </div>
              <div>
                <h1 className="text-lg font-bold tracking-tight text-white">
                  neo-fund{' '}
                  <span className="font-normal text-slate-400">— Public Track Record</span>
                </h1>
                <p className="text-xs text-slate-500">
                  Unitized Vietnamese Equities Portfolio • 40:60 Core / Satellite
                </p>
              </div>
            </div>

            <button
              onClick={() => onTabChange('audit')}
              title="View SHA-256 hash-chain audit details"
              className={`inline-flex items-center gap-1.5 rounded-full px-2.5 py-1 text-xs font-medium ring-1 transition ${
                isVerified
                  ? 'bg-emerald-500/10 text-emerald-400 ring-emerald-500/30 hover:bg-emerald-500/20'
                  : 'bg-amber-500/10 text-amber-400 ring-amber-500/30 hover:bg-amber-500/20'
              }`}
            >
              <ShieldCheck className="h-3.5 w-3.5" />
              {isVerified ? `Verified (${verifiedDays}/${totalDays})` : 'Unverified'}
            </button>
          </div>

          <div className="flex flex-wrap items-center gap-3 text-xs text-slate-400">
            <span className="rounded-md border border-slate-800 bg-slate-900/70 px-2.5 py-1 font-mono text-slate-300">
              As of {asOfDate || '—'}
            </span>
            <a
              href="https://github.com/quentin-pham1248/neo-fund"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-1.5 rounded-md border border-slate-800 bg-slate-900/70 px-2.5 py-1 text-slate-300 transition hover:border-slate-700 hover:text-white"
            >
              GitHub
              <ExternalLink className="h-3 w-3" />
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
                className={`inline-flex shrink-0 items-center gap-2 border-b-2 px-4 py-2.5 text-sm font-medium transition ${
                  active
                    ? 'border-emerald-400 text-emerald-400'
                    : 'border-transparent text-slate-400 hover:border-slate-700 hover:text-slate-200'
                }`}
              >
                <Icon className="h-4 w-4" />
                {tab.label}
              </button>
            );
          })}
        </nav>
      </div>
    </header>
  );
}

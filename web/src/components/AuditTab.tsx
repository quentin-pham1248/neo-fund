import { ShieldCheck, Download, ExternalLink, FileJson, Lock, BookOpen } from 'lucide-react';
import type { PerformanceData } from '../types';
import { shortHash } from '../utils';

interface AuditTabProps {
  performance: PerformanceData;
}

export function AuditTab({ performance }: AuditTabProps) {
  const { metadata, series } = performance;
  const latest = series[series.length - 1];
  const totalDays = series.length;
  const verifiedDays = metadata.verified_days;
  const isVerified = totalDays > 0 && verifiedDays === totalDays;

  const downloads = [
    { name: 'performance.json', href: './data/performance.json', desc: 'Daily unitized NAV, TWR, benchmarks & SHA-256 chain' },
    { name: 'holdings.json', href: './data/holdings.json', desc: 'Normalized portfolio weights (stocks + cash = 100%)' },
    { name: 'trades.json', href: './data/trades.json', desc: 'Normalized trade executions as % of NAV' },
  ];

  return (
    <div className="space-y-6">
      {/* Hash-Chain Status */}
      <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-6">
        <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
          <div className="flex items-start gap-3">
            <div
              className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-lg ${
                isVerified
                  ? 'bg-emerald-500/15 text-emerald-400 ring-1 ring-emerald-500/40'
                  : 'bg-amber-500/15 text-amber-400 ring-1 ring-amber-500/40'
              }`}
            >
              <ShieldCheck className="h-5 w-5" />
            </div>
            <div>
              <h2 className="text-base font-semibold text-white">
                SHA-256 Hash-Chain Verification
              </h2>
              <p className="mt-0.5 text-sm text-slate-400">
                {isVerified
                  ? `Verified ${verifiedDays}/${totalDays} days — sequential integrity intact.`
                  : `${verifiedDays}/${totalDays} days verified.`}
              </p>
            </div>
          </div>

          <a
            href="https://github.com/quentin-pham1248/neo-fund/commits/main"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-700 bg-slate-800/80 px-3 py-1.5 text-xs font-medium text-slate-200 transition hover:bg-slate-700"
          >
            GitHub Commit History
            <ExternalLink className="h-3.5 w-3.5" />
          </a>
        </div>

        <div className="mt-5 grid grid-cols-1 gap-4 md:grid-cols-2">
          <div className="rounded-lg border border-slate-800 bg-slate-950/70 p-4">
            <p className="flex items-center gap-1.5 text-xs font-medium uppercase tracking-wider text-slate-400">
              <Lock className="h-3.5 w-3.5 text-emerald-400" />
              Latest SHA-256 Hash
            </p>
            <p className="mt-2 break-all font-mono text-xs text-emerald-300">
              {metadata.latest_hash || latest?.hash || '—'}
            </p>
          </div>
          <div className="rounded-lg border border-slate-800 bg-slate-950/70 p-4">
            <p className="text-xs font-medium uppercase tracking-wider text-slate-400">
              Previous Hash
            </p>
            <p className="mt-2 break-all font-mono text-xs text-slate-300">
              {latest?.prev_hash || '—'}
            </p>
          </div>
        </div>

        <div className="mt-4 flex flex-wrap gap-x-6 gap-y-2 text-xs text-slate-400">
          <span>
            Generated: <span className="font-mono text-slate-200">{metadata.generated_at}</span>
          </span>
          <span>
            Base NAV: <span className="font-mono text-slate-200">{metadata.base_nav.toLocaleString('en-US')}</span>
          </span>
          <span>
            Short Tip: <span className="font-mono text-slate-200">{shortHash(metadata.latest_hash)}</span>
          </span>
        </div>
      </div>

      {/* Download Raw Audit JSONs */}
      <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-6">
        <div className="mb-4 flex items-center gap-2">
          <FileJson className="h-4 w-4 text-emerald-400" />
          <h2 className="text-base font-semibold text-white">Public Audit Artifacts</h2>
        </div>
        <div className="grid grid-cols-1 gap-3 md:grid-cols-3">
          {downloads.map((d) => (
            <a
              key={d.name}
              href={d.href}
              download={d.name}
              className="group flex flex-col justify-between rounded-lg border border-slate-800 bg-slate-950/60 p-4 transition hover:border-emerald-500/50 hover:bg-slate-900"
            >
              <div>
                <div className="flex items-center justify-between">
                  <span className="font-mono text-sm font-semibold text-white group-hover:text-emerald-400">
                    {d.name}
                  </span>
                  <Download className="h-4 w-4 text-slate-500 group-hover:text-emerald-400" />
                </div>
                <p className="mt-2 text-xs text-slate-400">{d.desc}</p>
              </div>
              <span className="mt-3 text-xs font-medium text-emerald-400/90">
                Download JSON →
              </span>
            </a>
          ))}
        </div>
      </div>

      {/* Methodology Notes */}
      <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-6">
        <div className="mb-3 flex items-center gap-2">
          <BookOpen className="h-4 w-4 text-sky-400" />
          <h2 className="text-base font-semibold text-white">Methodology &amp; Privacy</h2>
        </div>
        <ul className="space-y-2.5 text-sm leading-relaxed text-slate-300">
          <li>
            <strong className="text-white">Unitized NAV (Base = 10,000):</strong> Portfolio value is
            expressed in unitized shares starting at 10,000.00 so performance is directly comparable
            without revealing underlying capital.
          </li>
          <li>
            <strong className="text-white">Time-Weighted Return (TWR):</strong> Daily returns are
            chain-linked to remove the effect of external cash inflows/outflows.
          </li>
          <li>
            <strong className="text-white">Benchmarks:</strong>{' '}
            <span className="font-mono text-xs text-slate-200">VNINDEX</span> is a price index
            (excludes dividends), whereas{' '}
            <span className="font-mono text-xs text-slate-200">FUEVFVND</span> is a tradable
            Diamond ETF used as an investable total-return proxy.
          </li>
          <li>
            <strong className="text-white">Strict Privacy:</strong> No absolute VND capital,
            account balances, or share quantities are published. Holdings and trades are normalized
            as percentages of total portfolio NAV.
          </li>
          <li>
            <strong className="text-white">Independent Verification:</strong> Run{' '}
            <code className="rounded bg-slate-950 px-1.5 py-0.5 font-mono text-xs text-emerald-300">
              python scripts/verify_audit.py
            </code>{' '}
            locally to recompute and validate the entire SHA-256 hash-chain.
          </li>
        </ul>
      </div>
    </div>
  );
}

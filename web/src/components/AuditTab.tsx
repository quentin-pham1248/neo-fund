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
      <div className="rounded-md border border-[#d0d7de] bg-white p-6">
        <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
          <div className="flex items-start gap-3">
            <div
              className={`flex h-10 w-10 shrink-0 items-center justify-center rounded-md border ${
                isVerified
                  ? 'border-[#1a7f37]/30 bg-[#dafbe1] text-[#1a7f37]'
                  : 'border-[#9a6700]/30 bg-[#fff8c5] text-[#9a6700]'
              }`}
            >
              <ShieldCheck className="h-5 w-5" />
            </div>
            <div>
              <h2 className="text-base font-semibold text-[#1f2328]">
                SHA-256 Hash-Chain Verification
              </h2>
              <p className="mt-0.5 text-sm text-[#656d76]">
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
            className="inline-flex items-center gap-1.5 rounded-md border border-[#d0d7de] bg-[#f6f8fa] px-3 py-1.5 text-xs font-medium text-[#1f2328] transition hover:bg-[#f3f4f6]"
          >
            GitHub Commit History
            <ExternalLink className="h-3.5 w-3.5 text-[#656d76]" />
          </a>
        </div>

        <div className="mt-5 grid grid-cols-1 gap-4 md:grid-cols-2">
          <div className="rounded-md border border-[#d0d7de] bg-[#f6f8fa] p-4">
            <p className="flex items-center gap-1.5 text-xs font-medium uppercase tracking-wider text-[#656d76]">
              <Lock className="h-3.5 w-3.5 text-[#1a7f37]" />
              Latest SHA-256 Hash
            </p>
            <p className="mt-2 break-all font-mono text-xs text-[#1a7f37]">
              {metadata.latest_hash || latest?.hash || '—'}
            </p>
          </div>
          <div className="rounded-md border border-[#d0d7de] bg-[#f6f8fa] p-4">
            <p className="text-xs font-medium uppercase tracking-wider text-[#656d76]">
              Previous Hash
            </p>
            <p className="mt-2 break-all font-mono text-xs text-[#1f2328]">
              {latest?.prev_hash || '—'}
            </p>
          </div>
        </div>

        <div className="mt-4 flex flex-wrap gap-x-6 gap-y-2 text-xs text-[#656d76]">
          <span>
            Generated: <span className="font-mono text-[#1f2328]">{metadata.generated_at}</span>
          </span>
          <span>
            Base NAV: <span className="font-mono text-[#1f2328]">{metadata.base_nav.toLocaleString('en-US')}</span>
          </span>
          <span>
            Short Tip: <span className="font-mono text-[#1f2328]">{shortHash(metadata.latest_hash)}</span>
          </span>
        </div>
      </div>

      {/* Download Raw Audit JSONs */}
      <div className="rounded-md border border-[#d0d7de] bg-white p-6">
        <div className="mb-4 flex items-center gap-2">
          <FileJson className="h-4 w-4 text-[#1a7f37]" />
          <h2 className="text-base font-semibold text-[#1f2328]">Public Audit Artifacts</h2>
        </div>
        <div className="grid grid-cols-1 gap-3 md:grid-cols-3">
          {downloads.map((d) => (
            <a
              key={d.name}
              href={d.href}
              download={d.name}
              className="group flex flex-col justify-between rounded-md border border-[#d0d7de] bg-[#f6f8fa] p-4 transition hover:border-[#0969da] hover:bg-white"
            >
              <div>
                <div className="flex items-center justify-between">
                  <span className="font-mono text-sm font-semibold text-[#0969da]">
                    {d.name}
                  </span>
                  <Download className="h-4 w-4 text-[#656d76] group-hover:text-[#0969da]" />
                </div>
                <p className="mt-2 text-xs text-[#656d76]">{d.desc}</p>
              </div>
              <span className="mt-3 text-xs font-medium text-[#0969da]">
                Download JSON →
              </span>
            </a>
          ))}
        </div>
      </div>

      {/* Methodology Notes */}
      <div className="rounded-md border border-[#d0d7de] bg-white p-6">
        <div className="mb-3 flex items-center gap-2">
          <BookOpen className="h-4 w-4 text-[#0969da]" />
          <h2 className="text-base font-semibold text-[#1f2328]">Methodology &amp; Privacy</h2>
        </div>
        <ul className="space-y-2.5 text-sm leading-relaxed text-[#1f2328]">
          <li>
            <strong>Unitized NAV (Base = 10,000):</strong> Portfolio value is
            expressed in unitized shares starting at 10,000.00 so performance is directly comparable
            without revealing underlying capital.
          </li>
          <li>
            <strong>Time-Weighted Return (TWR):</strong> Daily returns are
            chain-linked to remove the effect of external cash inflows/outflows.
          </li>
          <li>
            <strong>Benchmarks:</strong>{' '}
            <span className="rounded bg-[#eff1f3] px-1 py-0.5 font-mono text-xs text-[#1f2328]">VNINDEX</span> is a price index
            (excludes dividends), whereas{' '}
            <span className="rounded bg-[#eff1f3] px-1 py-0.5 font-mono text-xs text-[#1f2328]">FUEVFVND</span> is a tradable
            Diamond ETF used as an investable total-return proxy.
          </li>
          <li>
            <strong>Strict Privacy:</strong> No absolute VND capital,
            account balances, or share quantities are published. Holdings and trades are normalized
            as percentages of total portfolio NAV.
          </li>
          <li>
            <strong>Independent Verification:</strong> Run{' '}
            <code className="rounded bg-[#eff1f3] px-1.5 py-0.5 font-mono text-xs text-[#1a7f37]">
              python scripts/verify_audit.py
            </code>{' '}
            locally to recompute and validate the entire SHA-256 hash-chain.
          </li>
        </ul>
      </div>
    </div>
  );
}

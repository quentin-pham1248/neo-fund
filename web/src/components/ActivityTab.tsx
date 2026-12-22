import { useMemo, useState } from 'react';
import { Search } from 'lucide-react';
import type { TradesData } from '../types';
import { formatPct, formatPrice } from '../utils';

interface ActivityTabProps {
  data: TradesData;
}

export function ActivityTab({ data }: ActivityTabProps) {
  const [symbolQuery, setSymbolQuery] = useState('');
  const [sleeveFilter, setSleeveFilter] = useState('ALL');
  const [actionFilter, setActionFilter] = useState('ALL');

  const filtered = useMemo(() => {
    const q = symbolQuery.trim().toUpperCase();
    return [...data.items]
      .filter((t) => {
        if (q && !t.symbol.toUpperCase().includes(q)) return false;
        if (sleeveFilter !== 'ALL' && t.sleeve !== sleeveFilter) return false;
        if (actionFilter !== 'ALL' && t.action.toUpperCase() !== actionFilter) return false;
        return true;
      })
      .sort((a, b) => b.date.localeCompare(a.date));
  }, [data.items, symbolQuery, sleeveFilter, actionFilter]);

  return (
    <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
      <div className="mb-5 flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
        <div>
          <h2 className="text-base font-semibold text-white">Normalized Trade Log</h2>
          <p className="text-xs text-slate-400">
            Showing {filtered.length} of {data.items.length} executions • Impact reported as % of NAV
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <div className="relative">
            <Search className="pointer-events-none absolute left-2.5 top-2 h-4 w-4 text-slate-500" />
            <input
              type="text"
              value={symbolQuery}
              onChange={(e) => setSymbolQuery(e.target.value)}
              placeholder="Filter symbol..."
              className="w-40 rounded-lg border border-slate-800 bg-slate-950 py-1.5 pl-8 pr-3 text-xs text-slate-200 placeholder-slate-500 focus:border-emerald-500 focus:outline-none"
            />
          </div>

          <select
            value={sleeveFilter}
            onChange={(e) => setSleeveFilter(e.target.value)}
            className="rounded-lg border border-slate-800 bg-slate-950 px-2.5 py-1.5 text-xs text-slate-200 focus:border-emerald-500 focus:outline-none"
          >
            <option value="ALL">All Sleeves</option>
            <option value="CORE">CORE</option>
            <option value="SATELLITE">SATELLITE</option>
          </select>

          <select
            value={actionFilter}
            onChange={(e) => setActionFilter(e.target.value)}
            className="rounded-lg border border-slate-800 bg-slate-950 px-2.5 py-1.5 text-xs text-slate-200 focus:border-emerald-500 focus:outline-none"
          >
            <option value="ALL">All Actions</option>
            <option value="BUY">BUY</option>
            <option value="SELL">SELL</option>
          </select>
        </div>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full min-w-[680px] text-left text-sm">
          <thead>
            <tr className="border-b border-slate-800 text-xs uppercase tracking-wider text-slate-400">
              <th className="py-3 pr-4">Date</th>
              <th className="px-4 py-3">Symbol</th>
              <th className="px-4 py-3">Action</th>
              <th className="px-4 py-3">Sleeve</th>
              <th className="px-4 py-3 text-right">Price</th>
              <th className="px-4 py-3 text-right">NAV Impact %</th>
              <th className="py-3 pl-4 text-right">Fee / Tax %</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/60">
            {filtered.map((t, idx) => {
              const isBuy = t.action.toUpperCase() === 'BUY';
              return (
                <tr key={`${t.date}-${t.symbol}-${idx}`} className="transition hover:bg-slate-800/30">
                  <td className="py-3 pr-4 font-mono text-xs text-slate-300 tabular-nums">
                    {t.date}
                  </td>
                  <td className="px-4 py-3 font-mono font-semibold text-white">{t.symbol}</td>
                  <td className="px-4 py-3">
                    <span
                      className={`inline-flex rounded-full px-2 py-0.5 text-xs font-semibold ${
                        isBuy
                          ? 'bg-emerald-500/15 text-emerald-400 ring-1 ring-emerald-500/30'
                          : 'bg-rose-500/15 text-rose-400 ring-1 ring-rose-500/30'
                      }`}
                    >
                      {t.action.toUpperCase()}
                    </span>
                  </td>
                  <td className="px-4 py-3">
                    <span
                      className={`inline-flex rounded-full px-2 py-0.5 text-xs font-medium ${
                        t.sleeve === 'CORE'
                          ? 'bg-sky-500/15 text-sky-300'
                          : 'bg-amber-500/15 text-amber-300'
                      }`}
                    >
                      {t.sleeve}
                    </span>
                  </td>
                  <td className="px-4 py-3 text-right font-mono text-slate-200 tabular-nums">
                    {formatPrice(t.price)}
                  </td>
                  <td
                    className={`px-4 py-3 text-right font-mono tabular-nums ${
                      t.nav_impact_pct >= 0 ? 'text-emerald-400' : 'text-rose-400'
                    }`}
                  >
                    {formatPct(t.nav_impact_pct, 2)}
                  </td>
                  <td className="py-3 pl-4 text-right font-mono text-slate-400 tabular-nums">
                    {t.fee_tax_pct.toFixed(3)}%
                  </td>
                </tr>
              );
            })}
            {filtered.length === 0 && (
              <tr>
                <td colSpan={7} className="py-8 text-center text-sm text-slate-500">
                  No trades match the current filters.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}

import { useMemo, useState } from 'react';
import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
} from 'recharts';
import type { HoldingsData, Sleeve } from '../types';
import { formatPct, formatPrice } from '../utils';

interface HoldingsTabProps {
  data: HoldingsData;
}

type SleeveFilter = 'ALL' | Sleeve;

export function HoldingsTab({ data }: HoldingsTabProps) {
  const [filter, setFilter] = useState<SleeveFilter>('ALL');

  const equityPct = useMemo(
    () => Number(data.items.reduce((acc, i) => acc + i.weight_pct, 0).toFixed(2)),
    [data.items]
  );

  const filteredItems = useMemo(() => {
    const list = filter === 'ALL' ? data.items : data.items.filter((i) => i.sleeve === filter);
    return [...list].sort((a, b) => b.weight_pct - a.weight_pct);
  }, [data.items, filter]);

  const totalRowWeight = useMemo(() => {
    const itemsSum = data.items.reduce((acc, i) => acc + i.weight_pct, 0);
    return itemsSum + data.cash_pct;
  }, [data.items, data.cash_pct]);

  const assetMix = [
    { name: 'Equity', value: equityPct, color: '#10b981' },
    { name: 'Cash', value: data.cash_pct, color: '#475569' },
  ];

  const sleeveMix = [
    { name: 'CORE (target 40%)', value: data.sleeves.core_pct, color: '#38bdf8' },
    { name: 'SATELLITE (target 60%)', value: data.sleeves.satellite_pct, color: '#fbbf24' },
    { name: 'Cash', value: data.cash_pct, color: '#475569' },
  ];

  return (
    <div className="space-y-6">
      {/* Allocation Overview */}
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        {/* Equity vs Cash */}
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
          <h2 className="text-base font-semibold text-white">Equity vs Cash</h2>
          <p className="text-xs text-slate-400">Weights only — no VND or share counts exposed</p>
          <div className="mt-4 flex flex-col items-center gap-6 sm:flex-row">
            <div className="h-44 w-44 shrink-0">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={assetMix}
                    dataKey="value"
                    nameKey="name"
                    innerRadius={48}
                    outerRadius={72}
                    paddingAngle={2}
                  >
                    {assetMix.map((entry) => (
                      <Cell key={entry.name} fill={entry.color} stroke="none" />
                    ))}
                  </Pie>
                  <Tooltip
                    contentStyle={{
                      backgroundColor: '#0f172a',
                      border: '1px solid #334155',
                      borderRadius: '0.5rem',
                      fontSize: '12px',
                    }}
                    formatter={(v: number) => [`${v.toFixed(2)}%`, 'Weight']}
                  />
                </PieChart>
              </ResponsiveContainer>
            </div>
            <div className="w-full space-y-3">
              {assetMix.map((m) => (
                <div key={m.name}>
                  <div className="mb-1 flex justify-between text-xs">
                    <span className="flex items-center gap-2 text-slate-300">
                      <span
                        className="h-2.5 w-2.5 rounded-full"
                        style={{ backgroundColor: m.color }}
                      />
                      {m.name}
                    </span>
                    <span className="font-mono font-semibold text-white tabular-nums">
                      {m.value.toFixed(2)}%
                    </span>
                  </div>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800">
                    <div
                      className="h-full rounded-full"
                      style={{
                        width: `${Math.min(100, Math.max(0, m.value))}%`,
                        backgroundColor: m.color,
                      }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* CORE vs SATELLITE */}
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
          <h2 className="text-base font-semibold text-white">CORE vs SATELLITE</h2>
          <p className="text-xs text-slate-400">Strategic target allocation: 40% CORE / 60% SATELLITE</p>
          <div className="mt-4 flex flex-col items-center gap-6 sm:flex-row">
            <div className="h-44 w-44 shrink-0">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={sleeveMix}
                    dataKey="value"
                    nameKey="name"
                    innerRadius={48}
                    outerRadius={72}
                    paddingAngle={2}
                  >
                    {sleeveMix.map((entry) => (
                      <Cell key={entry.name} fill={entry.color} stroke="none" />
                    ))}
                  </Pie>
                  <Tooltip
                    contentStyle={{
                      backgroundColor: '#0f172a',
                      border: '1px solid #334155',
                      borderRadius: '0.5rem',
                      fontSize: '12px',
                    }}
                    formatter={(v: number) => [`${v.toFixed(2)}%`, 'Weight']}
                  />
                </PieChart>
              </ResponsiveContainer>
            </div>
            <div className="w-full space-y-3">
              {sleeveMix.map((m) => (
                <div key={m.name}>
                  <div className="mb-1 flex justify-between text-xs">
                    <span className="flex items-center gap-2 text-slate-300">
                      <span
                        className="h-2.5 w-2.5 rounded-full"
                        style={{ backgroundColor: m.color }}
                      />
                      {m.name}
                    </span>
                    <span className="font-mono font-semibold text-white tabular-nums">
                      {m.value.toFixed(2)}%
                    </span>
                  </div>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-slate-800">
                    <div
                      className="h-full rounded-full"
                      style={{
                        width: `${Math.min(100, Math.max(0, m.value))}%`,
                        backgroundColor: m.color,
                      }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* Holdings Table */}
      <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
        <div className="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="text-base font-semibold text-white">Portfolio Holdings</h2>
            <p className="text-xs text-slate-400">
              As of {data.as_of} • Weights sum to {totalRowWeight.toFixed(2)}%
            </p>
          </div>
          <div className="inline-flex rounded-lg border border-slate-800 bg-slate-950 p-0.5">
            {(['ALL', 'CORE', 'SATELLITE'] as SleeveFilter[]).map((s) => (
              <button
                key={s}
                onClick={() => setFilter(s)}
                className={`rounded-md px-3 py-1 text-xs font-medium transition ${
                  filter === s
                    ? 'bg-slate-800 text-white'
                    : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                {s === 'ALL' ? 'All' : s}
              </button>
            ))}
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full min-w-[680px] text-left text-sm">
            <thead>
              <tr className="border-b border-slate-800 text-xs uppercase tracking-wider text-slate-400">
                <th className="py-3 pr-4">Symbol</th>
                <th className="px-4 py-3">Sleeve</th>
                <th className="px-4 py-3">Sector</th>
                <th className="px-4 py-3">Weight %</th>
                <th className="px-4 py-3 text-right">Close</th>
                <th className="px-4 py-3 text-right">Unrealized P&amp;L %</th>
                <th className="py-3 pl-4 text-right">Day %</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60">
              {filteredItems.map((item) => (
                <tr key={item.symbol} className="transition hover:bg-slate-800/30">
                  <td className="py-3 pr-4 font-mono font-semibold text-white">
                    {item.symbol}
                  </td>
                  <td className="px-4 py-3">
                    <span
                      className={`inline-flex rounded-full px-2 py-0.5 text-xs font-medium ${
                        item.sleeve === 'CORE'
                          ? 'bg-sky-500/15 text-sky-300 ring-1 ring-sky-500/30'
                          : 'bg-amber-500/15 text-amber-300 ring-1 ring-amber-500/30'
                      }`}
                    >
                      {item.sleeve}
                    </span>
                  </td>
                  <td className="px-4 py-3 text-slate-300">{item.sector}</td>
                  <td className="px-4 py-3">
                    <div className="flex items-center gap-3">
                      <span className="w-14 font-mono text-xs text-slate-200 tabular-nums">
                        {item.weight_pct.toFixed(2)}%
                      </span>
                      <div className="h-2 w-24 overflow-hidden rounded-full bg-slate-800">
                        <div
                          className={`h-full rounded-full ${
                            item.sleeve === 'CORE' ? 'bg-sky-400' : 'bg-amber-400'
                          }`}
                          style={{ width: `${Math.min(100, item.weight_pct * 3)}%` }}
                        />
                      </div>
                    </div>
                  </td>
                  <td className="px-4 py-3 text-right font-mono text-slate-200 tabular-nums">
                    {formatPrice(item.close_price)}
                  </td>
                  <td
                    className={`px-4 py-3 text-right font-mono font-medium tabular-nums ${
                      item.pnl_pct >= 0 ? 'text-emerald-400' : 'text-rose-400'
                    }`}
                  >
                    {formatPct(item.pnl_pct)}
                  </td>
                  <td
                    className={`py-3 pl-4 text-right font-mono tabular-nums ${
                      item.day_change_pct >= 0 ? 'text-emerald-400' : 'text-rose-400'
                    }`}
                  >
                    {formatPct(item.day_change_pct)}
                  </td>
                </tr>
              ))}

              {/* Cash Row */}
              <tr className="bg-slate-800/20 font-medium">
                <td className="py-3 pr-4 font-mono text-slate-200">CASH</td>
                <td className="px-4 py-3">
                  <span className="inline-flex rounded-full bg-slate-700/50 px-2 py-0.5 text-xs text-slate-300">
                    LIQUID
                  </span>
                </td>
                <td className="px-4 py-3 text-slate-400">Cash &amp; Equivalents</td>
                <td className="px-4 py-3">
                  <div className="flex items-center gap-3">
                    <span className="w-14 font-mono text-xs text-slate-200 tabular-nums">
                      {data.cash_pct.toFixed(2)}%
                    </span>
                    <div className="h-2 w-24 overflow-hidden rounded-full bg-slate-800">
                      <div
                        className="h-full rounded-full bg-slate-400"
                        style={{ width: `${Math.min(100, data.cash_pct * 3)}%` }}
                      />
                    </div>
                  </div>
                </td>
                <td className="px-4 py-3 text-right font-mono text-slate-500">—</td>
                <td className="px-4 py-3 text-right font-mono text-slate-500">—</td>
                <td className="py-3 pl-4 text-right font-mono text-slate-500">—</td>
              </tr>
            </tbody>
            <tfoot>
              <tr className="border-t border-slate-700 text-xs font-semibold text-slate-200">
                <td colSpan={3} className="py-3 pr-4 uppercase tracking-wider text-slate-400">
                  Total Portfolio
                </td>
                <td className="px-4 py-3 font-mono text-emerald-400 tabular-nums">
                  {totalRowWeight.toFixed(2)}%
                </td>
                <td colSpan={3} />
              </tr>
            </tfoot>
          </table>
        </div>
      </div>
    </div>
  );
}

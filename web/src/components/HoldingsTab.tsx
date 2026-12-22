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
    { name: 'Equity', value: equityPct, color: '#1a7f37' },
    { name: 'Cash', value: data.cash_pct, color: '#8c959f' },
  ];

  const sleeveMix = [
    { name: 'CORE (target 40%)', value: data.sleeves.core_pct, color: '#0969da' },
    { name: 'SATELLITE (target 60%)', value: data.sleeves.satellite_pct, color: '#bf8700' },
    { name: 'Cash', value: data.cash_pct, color: '#8c959f' },
  ];

  return (
    <div className="space-y-6">
      {/* Allocation Overview */}
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        {/* Equity vs Cash */}
        <div className="rounded-md border border-[#d0d7de] bg-white p-5">
          <h2 className="text-base font-semibold text-[#1f2328]">Equity vs Cash</h2>
          <p className="text-xs text-[#656d76]">Weights only — no VND or share counts exposed</p>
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
                      backgroundColor: '#ffffff',
                      border: '1px solid #d0d7de',
                      borderRadius: '0.375rem',
                      fontSize: '12px',
                      color: '#1f2328',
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
                    <span className="flex items-center gap-2 text-[#1f2328]">
                      <span
                        className="h-2.5 w-2.5 rounded-full"
                        style={{ backgroundColor: m.color }}
                      />
                      {m.name}
                    </span>
                    <span className="font-mono font-semibold text-[#1f2328] tabular-nums">
                      {m.value.toFixed(2)}%
                    </span>
                  </div>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-[#eaeef2]">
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
        <div className="rounded-md border border-[#d0d7de] bg-white p-5">
          <h2 className="text-base font-semibold text-[#1f2328]">CORE vs SATELLITE</h2>
          <p className="text-xs text-[#656d76]">Strategic target allocation: 40% CORE / 60% SATELLITE</p>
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
                      backgroundColor: '#ffffff',
                      border: '1px solid #d0d7de',
                      borderRadius: '0.375rem',
                      fontSize: '12px',
                      color: '#1f2328',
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
                    <span className="flex items-center gap-2 text-[#1f2328]">
                      <span
                        className="h-2.5 w-2.5 rounded-full"
                        style={{ backgroundColor: m.color }}
                      />
                      {m.name}
                    </span>
                    <span className="font-mono font-semibold text-[#1f2328] tabular-nums">
                      {m.value.toFixed(2)}%
                    </span>
                  </div>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-[#eaeef2]">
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
      <div className="rounded-md border border-[#d0d7de] bg-white p-5">
        <div className="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="text-base font-semibold text-[#1f2328]">Portfolio Holdings</h2>
            <p className="text-xs text-[#656d76]">
              As of {data.as_of} • Weights sum to {totalRowWeight.toFixed(2)}%
            </p>
          </div>
          <div className="inline-flex rounded-md border border-[#d0d7de] bg-[#f6f8fa] p-0.5">
            {(['ALL', 'CORE', 'SATELLITE'] as SleeveFilter[]).map((s) => (
              <button
                key={s}
                onClick={() => setFilter(s)}
                className={`rounded px-3 py-1 text-xs font-medium transition ${
                  filter === s
                    ? 'bg-white text-[#1f2328] shadow-sm'
                    : 'text-[#656d76] hover:text-[#1f2328]'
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
              <tr className="border-b border-[#d0d7de] text-xs uppercase tracking-wider text-[#656d76]">
                <th className="py-3 pr-4">Symbol</th>
                <th className="px-4 py-3">Sleeve</th>
                <th className="px-4 py-3">Sector</th>
                <th className="px-4 py-3">Weight %</th>
                <th className="px-4 py-3 text-right">Close</th>
                <th className="px-4 py-3 text-right">Unrealized P&amp;L %</th>
                <th className="py-3 pl-4 text-right">Day %</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#d8dee4]">
              {filteredItems.map((item) => (
                <tr key={item.symbol} className="transition hover:bg-[#f6f8fa]">
                  <td className="py-3 pr-4 font-mono font-semibold text-[#0969da]">
                    {item.symbol}
                  </td>
                  <td className="px-4 py-3">
                    <span
                      className={`inline-flex rounded-full border px-2 py-0.5 text-xs font-medium ${
                        item.sleeve === 'CORE'
                          ? 'border-[#0969da]/30 bg-[#ddf4ff] text-[#0969da]'
                          : 'border-[#9a6700]/30 bg-[#fff8c5] text-[#9a6700]'
                      }`}
                    >
                      {item.sleeve}
                    </span>
                  </td>
                  <td className="px-4 py-3 text-[#656d76]">{item.sector}</td>
                  <td className="px-4 py-3">
                    <div className="flex items-center gap-3">
                      <span className="w-14 font-mono text-xs text-[#1f2328] tabular-nums">
                        {item.weight_pct.toFixed(2)}%
                      </span>
                      <div className="h-2 w-24 overflow-hidden rounded-full bg-[#eaeef2]">
                        <div
                          className={`h-full rounded-full ${
                            item.sleeve === 'CORE' ? 'bg-[#0969da]' : 'bg-[#bf8700]'
                          }`}
                          style={{ width: `${Math.min(100, item.weight_pct * 3)}%` }}
                        />
                      </div>
                    </div>
                  </td>
                  <td className="px-4 py-3 text-right font-mono text-[#1f2328] tabular-nums">
                    {formatPrice(item.close_price)}
                  </td>
                  <td
                    className={`px-4 py-3 text-right font-mono font-medium tabular-nums ${
                      item.pnl_pct >= 0 ? 'text-[#1a7f37]' : 'text-[#cf222e]'
                    }`}
                  >
                    {formatPct(item.pnl_pct)}
                  </td>
                  <td
                    className={`py-3 pl-4 text-right font-mono tabular-nums ${
                      item.day_change_pct >= 0 ? 'text-[#1a7f37]' : 'text-[#cf222e]'
                    }`}
                  >
                    {formatPct(item.day_change_pct)}
                  </td>
                </tr>
              ))}

              {/* Cash Row */}
              <tr className="bg-[#f6f8fa] font-medium">
                <td className="py-3 pr-4 font-mono text-[#1f2328]">CASH</td>
                <td className="px-4 py-3">
                  <span className="inline-flex rounded-full border border-[#d0d7de] bg-white px-2 py-0.5 text-xs text-[#656d76]">
                    LIQUID
                  </span>
                </td>
                <td className="px-4 py-3 text-[#656d76]">Cash &amp; Equivalents</td>
                <td className="px-4 py-3">
                  <div className="flex items-center gap-3">
                    <span className="w-14 font-mono text-xs text-[#1f2328] tabular-nums">
                      {data.cash_pct.toFixed(2)}%
                    </span>
                    <div className="h-2 w-24 overflow-hidden rounded-full bg-[#eaeef2]">
                      <div
                        className="h-full rounded-full bg-[#8c959f]"
                        style={{ width: `${Math.min(100, data.cash_pct * 3)}%` }}
                      />
                    </div>
                  </div>
                </td>
                <td className="px-4 py-3 text-right font-mono text-[#8c959f]">—</td>
                <td className="px-4 py-3 text-right font-mono text-[#8c959f]">—</td>
                <td className="py-3 pl-4 text-right font-mono text-[#8c959f]">—</td>
              </tr>
            </tbody>
            <tfoot>
              <tr className="border-t border-[#d0d7de] text-xs font-semibold text-[#1f2328]">
                <td colSpan={3} className="py-3 pr-4 uppercase tracking-wider text-[#656d76]">
                  Total Portfolio
                </td>
                <td className="px-4 py-3 font-mono text-[#1a7f37] tabular-nums">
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

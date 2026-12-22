import { useMemo, useState } from 'react';
import {
  ResponsiveContainer,
  LineChart,
  Line,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ReferenceLine,
  Legend,
} from 'recharts';
import type { PerformanceData, Timeframe } from '../types';
import {
  formatNav,
  formatPct,
  filterSeriesByTimeframe,
  rebaseSeries,
  computeMonthlyReturns,
} from '../utils';

interface OverviewTabProps {
  data: PerformanceData;
}

const TIMEFRAMES: Timeframe[] = ['1M', '3M', 'YTD', '1Y', 'ALL'];
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

function cellColor(val: number | undefined): string {
  if (val === undefined) return 'bg-slate-900/40 text-slate-600';
  if (val >= 5) return 'bg-emerald-500/35 text-emerald-100';
  if (val >= 2) return 'bg-emerald-500/20 text-emerald-200';
  if (val > 0) return 'bg-emerald-500/10 text-emerald-300';
  if (val === 0) return 'bg-slate-800/60 text-slate-300';
  if (val > -2) return 'bg-rose-500/10 text-rose-300';
  if (val > -5) return 'bg-rose-500/20 text-rose-200';
  return 'bg-rose-500/35 text-rose-100';
}

export function OverviewTab({ data }: OverviewTabProps) {
  const [timeframe, setTimeframe] = useState<Timeframe>('ALL');
  const [showCore, setShowCore] = useState(false);
  const [showSatellite, setShowSatellite] = useState(false);

  const series = data.series;
  const latest = series[series.length - 1];

  const maxDrawdown = useMemo(() => {
    if (series.length === 0) return 0;
    return Math.min(...series.map((p) => p.drawdown_pct));
  }, [series]);

  const alphaVnindex = latest ? latest.twr_pct - latest.vnindex_pct : 0;
  const alphaFuevfvnd = latest ? latest.twr_pct - latest.fuevfvnd_pct : 0;

  const chartSeries = useMemo(() => {
    const filtered = filterSeriesByTimeframe(series, timeframe);
    return timeframe === 'ALL' ? filtered : rebaseSeries(filtered);
  }, [series, timeframe]);

  const drawdownSeries = useMemo(() => {
    return filterSeriesByTimeframe(series, timeframe);
  }, [series, timeframe]);

  const monthlyRows = useMemo(() => computeMonthlyReturns(series), [series]);

  const kpis = [
    {
      label: 'NAV / Unit',
      value: latest ? formatNav(latest.nav_per_unit) : '—',
      sub: `Base ${formatNav(data.metadata.base_nav)}`,
      tone: 'text-white',
    },
    {
      label: 'TWR (Total)',
      value: latest ? formatPct(latest.twr_pct) : '—',
      sub: `CORE ${latest ? formatPct(latest.core_twr_pct) : '—'} • SAT ${latest ? formatPct(latest.satellite_twr_pct) : '—'}`,
      tone: latest && latest.twr_pct >= 0 ? 'text-emerald-400' : 'text-rose-400',
    },
    {
      label: 'Alpha vs VNINDEX',
      value: latest ? formatPct(alphaVnindex) : '—',
      sub: `VNINDEX ${latest ? formatPct(latest.vnindex_pct) : '—'}`,
      tone: alphaVnindex >= 0 ? 'text-emerald-400' : 'text-rose-400',
    },
    {
      label: 'Alpha vs FUEVFVND',
      value: latest ? formatPct(alphaFuevfvnd) : '—',
      sub: `FUEVFVND ${latest ? formatPct(latest.fuevfvnd_pct) : '—'}`,
      tone: alphaFuevfvnd >= 0 ? 'text-emerald-400' : 'text-rose-400',
    },
    {
      label: 'Max Drawdown',
      value: formatPct(maxDrawdown, 2, false),
      sub: `Current ${latest ? formatPct(latest.drawdown_pct, 2, false) : '—'}`,
      tone: 'text-rose-400',
    },
  ];

  return (
    <div className="space-y-6">
      {/* KPI Cards */}
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-5">
        {kpis.map((k) => (
          <div
            key={k.label}
            className="rounded-xl border border-slate-800 bg-slate-900/60 p-4 shadow-sm"
          >
            <p className="text-xs font-medium uppercase tracking-wider text-slate-400">
              {k.label}
            </p>
            <p className={`mt-2 font-mono text-2xl font-bold tabular-nums ${k.tone}`}>
              {k.value}
            </p>
            <p className="mt-1 text-xs text-slate-500 tabular-nums">{k.sub}</p>
          </div>
        ))}
      </div>

      {/* Cumulative Performance Chart */}
      <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
        <div className="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="text-base font-semibold text-white">Cumulative Performance (TWR %)</h2>
            <p className="text-xs text-slate-400">
              neo-fund Total vs VNINDEX &amp; FUEVFVND ETF
              {timeframe !== 'ALL' ? ` — rebased to 0% over ${timeframe}` : ''}
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            {/* Sleeve Toggles */}
            <button
              onClick={() => setShowCore((v) => !v)}
              className={`rounded-md px-2.5 py-1 text-xs font-medium ring-1 transition ${
                showCore
                  ? 'bg-sky-500/20 text-sky-300 ring-sky-500/50'
                  : 'bg-slate-800/60 text-slate-400 ring-slate-700 hover:text-slate-200'
              }`}
            >
              CORE
            </button>
            <button
              onClick={() => setShowSatellite((v) => !v)}
              className={`rounded-md px-2.5 py-1 text-xs font-medium ring-1 transition ${
                showSatellite
                  ? 'bg-amber-500/20 text-amber-300 ring-amber-500/50'
                  : 'bg-slate-800/60 text-slate-400 ring-slate-700 hover:text-slate-200'
              }`}
            >
              SATELLITE
            </button>

            <div className="mx-1 hidden h-5 w-px bg-slate-800 sm:block" />

            {/* Timeframe Selector */}
            <div className="inline-flex rounded-lg border border-slate-800 bg-slate-950 p-0.5">
              {TIMEFRAMES.map((tf) => (
                <button
                  key={tf}
                  onClick={() => setTimeframe(tf)}
                  className={`rounded-md px-2.5 py-1 text-xs font-medium transition ${
                    timeframe === tf
                      ? 'bg-slate-800 text-white'
                      : 'text-slate-400 hover:text-slate-200'
                  }`}
                >
                  {tf}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="h-80 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={chartSeries} margin={{ top: 8, right: 16, left: 0, bottom: 0 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
              <XAxis
                dataKey="date"
                stroke="#64748b"
                tick={{ fontSize: 11, fill: '#94a3b8' }}
                minTickGap={32}
              />
              <YAxis
                stroke="#64748b"
                tick={{ fontSize: 11, fill: '#94a3b8' }}
                tickFormatter={(v) => `${v}%`}
                width={52}
              />
              <ReferenceLine y={0} stroke="#475569" strokeDasharray="2 2" />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#0f172a',
                  border: '1px solid #334155',
                  borderRadius: '0.5rem',
                  fontSize: '12px',
                }}
                labelStyle={{ color: '#e2e8f0', marginBottom: '4px', fontFamily: 'monospace' }}
                formatter={(value: number, name: string) => [formatPct(value), name]}
              />
              <Legend wrapperStyle={{ fontSize: '12px' }} />
              <Line
                type="monotone"
                dataKey="twr_pct"
                name="neo-fund Total"
                stroke="#10b981"
                strokeWidth={2.5}
                dot={false}
                activeDot={{ r: 4 }}
              />
              <Line
                type="monotone"
                dataKey="vnindex_pct"
                name="VNINDEX"
                stroke="#94a3b8"
                strokeWidth={1.75}
                strokeDasharray="4 4"
                dot={false}
              />
              <Line
                type="monotone"
                dataKey="fuevfvnd_pct"
                name="FUEVFVND"
                stroke="#a78bfa"
                strokeWidth={1.75}
                dot={false}
              />
              {showCore && (
                <Line
                  type="monotone"
                  dataKey="core_twr_pct"
                  name="CORE Sleeve"
                  stroke="#38bdf8"
                  strokeWidth={1.75}
                  dot={false}
                />
              )}
              {showSatellite && (
                <Line
                  type="monotone"
                  dataKey="satellite_twr_pct"
                  name="SATELLITE Sleeve"
                  stroke="#fbbf24"
                  strokeWidth={1.75}
                  dot={false}
                />
              )}
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Drawdown Chart */}
      <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
        <div className="mb-4">
          <h2 className="text-base font-semibold text-white">Drawdown (%)</h2>
          <p className="text-xs text-slate-400">Peak-to-trough decline comparison</p>
        </div>
        <div className="h-56 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <AreaChart data={drawdownSeries} margin={{ top: 8, right: 16, left: 0, bottom: 0 }}>
              <defs>
                <linearGradient id="ddGrad" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#f43f5e" stopOpacity={0.35} />
                  <stop offset="95%" stopColor="#f43f5e" stopOpacity={0.02} />
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
              <XAxis
                dataKey="date"
                stroke="#64748b"
                tick={{ fontSize: 11, fill: '#94a3b8' }}
                minTickGap={32}
              />
              <YAxis
                stroke="#64748b"
                tick={{ fontSize: 11, fill: '#94a3b8' }}
                tickFormatter={(v) => `${v}%`}
                width={52}
              />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#0f172a',
                  border: '1px solid #334155',
                  borderRadius: '0.5rem',
                  fontSize: '12px',
                }}
                formatter={(value: number, name: string) => [formatPct(value, 2, false), name]}
              />
              <Legend wrapperStyle={{ fontSize: '12px' }} />
              <Area
                type="monotone"
                dataKey="drawdown_pct"
                name="neo-fund"
                stroke="#f43f5e"
                fill="url(#ddGrad)"
                strokeWidth={2}
              />
              <Line
                type="monotone"
                dataKey="vnindex_drawdown_pct"
                name="VNINDEX"
                stroke="#94a3b8"
                strokeWidth={1.25}
                strokeDasharray="4 4"
                dot={false}
              />
              <Line
                type="monotone"
                dataKey="fuevfvnd_drawdown_pct"
                name="FUEVFVND"
                stroke="#a78bfa"
                strokeWidth={1.25}
                dot={false}
              />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Monthly Returns Heatmap */}
      <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-5">
        <div className="mb-4">
          <h2 className="text-base font-semibold text-white">Monthly Returns Heatmap</h2>
          <p className="text-xs text-slate-400">Unitized TWR % by calendar month</p>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full min-w-[720px] border-separate border-spacing-1 text-center text-xs">
            <thead>
              <tr>
                <th className="px-2 py-1.5 text-left font-medium text-slate-400">Year</th>
                {MONTHS.map((m) => (
                  <th key={m} className="px-2 py-1.5 font-medium text-slate-400">
                    {m}
                  </th>
                ))}
                <th className="px-2 py-1.5 font-semibold text-slate-200">YTD</th>
              </tr>
            </thead>
            <tbody>
              {monthlyRows.map((row) => (
                <tr key={row.year}>
                  <td className="px-2 py-2 text-left font-mono font-semibold text-slate-200">
                    {row.year}
                  </td>
                  {MONTHS.map((_, idx) => {
                    const v = row.months[idx + 1];
                    return (
                      <td
                        key={idx}
                        className={`rounded-md px-1.5 py-2 font-mono tabular-nums ${cellColor(v)}`}
                      >
                        {v === undefined ? '—' : `${v > 0 ? '+' : ''}${v.toFixed(1)}%`}
                      </td>
                    );
                  })}
                  <td
                    className={`rounded-md px-2 py-2 font-mono font-semibold tabular-nums ${cellColor(
                      row.ytd
                    )}`}
                  >
                    {formatPct(row.ytd, 2)}
                  </td>
                </tr>
              ))}
              {monthlyRows.length === 0 && (
                <tr>
                  <td colSpan={14} className="py-6 text-slate-500">
                    No monthly data available.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

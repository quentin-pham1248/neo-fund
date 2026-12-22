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
  if (val === undefined) return 'bg-[#f6f8fa] text-[#8c959f]';
  if (val >= 5) return 'bg-[#1a7f37]/80 text-white';
  if (val >= 2) return 'bg-[#4ac26b]/60 text-[#116329]';
  if (val > 0) return 'bg-[#dafbe1] text-[#1a7f37]';
  if (val === 0) return 'bg-[#eaeef2] text-[#57606a]';
  if (val > -2) return 'bg-[#ffebe9] text-[#cf222e]';
  if (val > -5) return 'bg-[#ff8182]/45 text-[#a40e26]';
  return 'bg-[#cf222e]/85 text-white';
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
      tone: 'text-[#1f2328]',
    },
    {
      label: 'TWR (Total)',
      value: latest ? formatPct(latest.twr_pct) : '—',
      sub: `CORE ${latest ? formatPct(latest.core_twr_pct) : '—'} • SAT ${latest ? formatPct(latest.satellite_twr_pct) : '—'}`,
      tone: latest && latest.twr_pct >= 0 ? 'text-[#1a7f37]' : 'text-[#cf222e]',
    },
    {
      label: 'Alpha vs VNINDEX',
      value: latest ? formatPct(alphaVnindex) : '—',
      sub: `VNINDEX ${latest ? formatPct(latest.vnindex_pct) : '—'}`,
      tone: alphaVnindex >= 0 ? 'text-[#1a7f37]' : 'text-[#cf222e]',
    },
    {
      label: 'Alpha vs FUEVFVND',
      value: latest ? formatPct(alphaFuevfvnd) : '—',
      sub: `FUEVFVND ${latest ? formatPct(latest.fuevfvnd_pct) : '—'}`,
      tone: alphaFuevfvnd >= 0 ? 'text-[#1a7f37]' : 'text-[#cf222e]',
    },
    {
      label: 'Max Drawdown',
      value: formatPct(maxDrawdown, 2, false),
      sub: `Current ${latest ? formatPct(latest.drawdown_pct, 2, false) : '—'}`,
      tone: 'text-[#cf222e]',
    },
  ];

  return (
    <div className="space-y-6">
      {/* KPI Cards */}
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-5">
        {kpis.map((k) => (
          <div
            key={k.label}
            className="rounded-md border border-[#d0d7de] bg-white p-4"
          >
            <p className="text-xs font-medium uppercase tracking-wider text-[#656d76]">
              {k.label}
            </p>
            <p className={`mt-2 font-mono text-2xl font-bold tabular-nums ${k.tone}`}>
              {k.value}
            </p>
            <p className="mt-1 text-xs text-[#656d76] tabular-nums">{k.sub}</p>
          </div>
        ))}
      </div>

      {/* Cumulative Performance Chart */}
      <div className="rounded-md border border-[#d0d7de] bg-white p-5">
        <div className="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="text-base font-semibold text-[#1f2328]">Cumulative Performance (TWR %)</h2>
            <p className="text-xs text-[#656d76]">
              neo-fund Total vs VNINDEX &amp; FUEVFVND ETF
              {timeframe !== 'ALL' ? ` — rebased to 0% over ${timeframe}` : ''}
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            {/* Sleeve Toggles */}
            <button
              onClick={() => setShowCore((v) => !v)}
              className={`rounded-md border px-2.5 py-1 text-xs font-medium transition ${
                showCore
                  ? 'border-[#0969da]/50 bg-[#ddf4ff] text-[#0969da]'
                  : 'border-[#d0d7de] bg-[#f6f8fa] text-[#656d76] hover:text-[#1f2328]'
              }`}
            >
              CORE
            </button>
            <button
              onClick={() => setShowSatellite((v) => !v)}
              className={`rounded-md border px-2.5 py-1 text-xs font-medium transition ${
                showSatellite
                  ? 'border-[#9a6700]/40 bg-[#fff8c5] text-[#9a6700]'
                  : 'border-[#d0d7de] bg-[#f6f8fa] text-[#656d76] hover:text-[#1f2328]'
              }`}
            >
              SATELLITE
            </button>

            <div className="mx-1 hidden h-5 w-px bg-[#d0d7de] sm:block" />

            {/* Timeframe Selector */}
            <div className="inline-flex rounded-md border border-[#d0d7de] bg-[#f6f8fa] p-0.5">
              {TIMEFRAMES.map((tf) => (
                <button
                  key={tf}
                  onClick={() => setTimeframe(tf)}
                  className={`rounded px-2.5 py-1 text-xs font-medium transition ${
                    timeframe === tf
                      ? 'bg-white text-[#1f2328] shadow-sm'
                      : 'text-[#656d76] hover:text-[#1f2328]'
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
              <CartesianGrid strokeDasharray="3 3" stroke="#d8dee4" />
              <XAxis
                dataKey="date"
                stroke="#d0d7de"
                tick={{ fontSize: 11, fill: '#656d76' }}
                minTickGap={32}
              />
              <YAxis
                stroke="#d0d7de"
                tick={{ fontSize: 11, fill: '#656d76' }}
                tickFormatter={(v) => `${v}%`}
                width={52}
              />
              <ReferenceLine y={0} stroke="#8c959f" strokeDasharray="2 2" />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#ffffff',
                  border: '1px solid #d0d7de',
                  borderRadius: '0.375rem',
                  fontSize: '12px',
                  color: '#1f2328',
                  boxShadow: '0 4px 12px rgba(140,149,159,0.2)',
                }}
                labelStyle={{ color: '#1f2328', marginBottom: '4px', fontFamily: 'monospace', fontWeight: 600 }}
                formatter={(value: number, name: string) => [formatPct(value), name]}
              />
              <Legend wrapperStyle={{ fontSize: '12px' }} />
              <Line
                type="monotone"
                dataKey="twr_pct"
                name="neo-fund Total"
                stroke="#1a7f37"
                strokeWidth={2.5}
                dot={false}
                activeDot={{ r: 4 }}
              />
              <Line
                type="monotone"
                dataKey="vnindex_pct"
                name="VNINDEX"
                stroke="#656d76"
                strokeWidth={1.75}
                strokeDasharray="4 4"
                dot={false}
              />
              <Line
                type="monotone"
                dataKey="fuevfvnd_pct"
                name="FUEVFVND"
                stroke="#8250df"
                strokeWidth={1.75}
                dot={false}
              />
              {showCore && (
                <Line
                  type="monotone"
                  dataKey="core_twr_pct"
                  name="CORE Sleeve"
                  stroke="#0969da"
                  strokeWidth={1.75}
                  dot={false}
                />
              )}
              {showSatellite && (
                <Line
                  type="monotone"
                  dataKey="satellite_twr_pct"
                  name="SATELLITE Sleeve"
                  stroke="#bf8700"
                  strokeWidth={1.75}
                  dot={false}
                />
              )}
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Drawdown Chart */}
      <div className="rounded-md border border-[#d0d7de] bg-white p-5">
        <div className="mb-4">
          <h2 className="text-base font-semibold text-[#1f2328]">Drawdown (%)</h2>
          <p className="text-xs text-[#656d76]">Peak-to-trough decline comparison</p>
        </div>
        <div className="h-56 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <AreaChart data={drawdownSeries} margin={{ top: 8, right: 16, left: 0, bottom: 0 }}>
              <defs>
                <linearGradient id="ddGrad" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#cf222e" stopOpacity={0.22} />
                  <stop offset="95%" stopColor="#cf222e" stopOpacity={0.02} />
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="#d8dee4" />
              <XAxis
                dataKey="date"
                stroke="#d0d7de"
                tick={{ fontSize: 11, fill: '#656d76' }}
                minTickGap={32}
              />
              <YAxis
                stroke="#d0d7de"
                tick={{ fontSize: 11, fill: '#656d76' }}
                tickFormatter={(v) => `${v}%`}
                width={52}
              />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#ffffff',
                  border: '1px solid #d0d7de',
                  borderRadius: '0.375rem',
                  fontSize: '12px',
                  color: '#1f2328',
                  boxShadow: '0 4px 12px rgba(140,149,159,0.2)',
                }}
                formatter={(value: number, name: string) => [formatPct(value, 2, false), name]}
              />
              <Legend wrapperStyle={{ fontSize: '12px' }} />
              <Area
                type="monotone"
                dataKey="drawdown_pct"
                name="neo-fund"
                stroke="#cf222e"
                fill="url(#ddGrad)"
                strokeWidth={2}
              />
              <Line
                type="monotone"
                dataKey="vnindex_drawdown_pct"
                name="VNINDEX"
                stroke="#656d76"
                strokeWidth={1.25}
                strokeDasharray="4 4"
                dot={false}
              />
              <Line
                type="monotone"
                dataKey="fuevfvnd_drawdown_pct"
                name="FUEVFVND"
                stroke="#8250df"
                strokeWidth={1.25}
                dot={false}
              />
            </AreaChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Monthly Returns Heatmap */}
      <div className="rounded-md border border-[#d0d7de] bg-white p-5">
        <div className="mb-4">
          <h2 className="text-base font-semibold text-[#1f2328]">Monthly Returns Heatmap</h2>
          <p className="text-xs text-[#656d76]">Unitized TWR % by calendar month</p>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full min-w-[720px] border-separate border-spacing-1 text-center text-xs">
            <thead>
              <tr>
                <th className="px-2 py-1.5 text-left font-medium text-[#656d76]">Year</th>
                {MONTHS.map((m) => (
                  <th key={m} className="px-2 py-1.5 font-medium text-[#656d76]">
                    {m}
                  </th>
                ))}
                <th className="px-2 py-1.5 font-semibold text-[#1f2328]">YTD</th>
              </tr>
            </thead>
            <tbody>
              {monthlyRows.map((row) => (
                <tr key={row.year}>
                  <td className="px-2 py-2 text-left font-mono font-semibold text-[#1f2328]">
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

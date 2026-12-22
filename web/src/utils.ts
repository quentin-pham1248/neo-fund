import type { PerformancePoint, Timeframe } from './types';

export function formatPct(val: number, decimals = 2, showSign = true): string {
  if (!Number.isFinite(val)) return '—';
  const sign = showSign && val > 0 ? '+' : '';
  return `${sign}${val.toFixed(decimals)}%`;
}

export function formatNav(val: number): string {
  if (!Number.isFinite(val)) return '—';
  return val.toLocaleString('en-US', {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

export function formatPrice(val: number): string {
  if (!Number.isFinite(val)) return '—';
  return val.toLocaleString('en-US', {
    minimumFractionDigits: val >= 1000 ? 0 : 2,
    maximumFractionDigits: val >= 1000 ? 0 : 2,
  });
}

export function shortHash(hash: string | undefined, len = 10): string {
  if (!hash) return '—';
  if (hash.length <= len * 2) return hash;
  return `${hash.slice(0, len)}…${hash.slice(-6)}`;
}

export function filterSeriesByTimeframe(
  series: PerformancePoint[],
  timeframe: Timeframe
): PerformancePoint[] {
  if (series.length === 0 || timeframe === 'ALL') return series;
  const lastDate = new Date(series[series.length - 1].date + 'T00:00:00Z');
  const start = new Date(lastDate);

  switch (timeframe) {
    case '1M':
      start.setUTCMonth(start.getUTCMonth() - 1);
      break;
    case '3M':
      start.setUTCMonth(start.getUTCMonth() - 3);
      break;
    case 'YTD':
      start.setUTCMonth(0, 1);
      break;
    case '1Y':
      start.setUTCFullYear(start.getUTCFullYear() - 1);
      break;
  }

  const startStr = start.toISOString().slice(0, 10);
  const filtered = series.filter((p) => p.date >= startStr);
  return filtered.length > 0 ? filtered : series;
}

/** Rebase cumulative % return series so the first point of the window starts at 0.00%. */
export function rebaseSeries(series: PerformancePoint[]) {
  if (series.length === 0) return [];
  const base = series[0];
  const rebase = (curr: number, start: number) =>
    ((1 + curr / 100) / (1 + start / 100) - 1) * 100;

  return series.map((p) => ({
    ...p,
    twr_pct: Number(rebase(p.twr_pct, base.twr_pct).toFixed(2)),
    core_twr_pct: Number(rebase(p.core_twr_pct, base.core_twr_pct).toFixed(2)),
    satellite_twr_pct: Number(
      rebase(p.satellite_twr_pct, base.satellite_twr_pct).toFixed(2)
    ),
    vnindex_pct: Number(rebase(p.vnindex_pct, base.vnindex_pct).toFixed(2)),
    fuevfvnd_pct: Number(rebase(p.fuevfvnd_pct, base.fuevfvnd_pct).toFixed(2)),
  }));
}

export interface MonthlyReturnRow {
  year: number;
  months: Record<number, number>; // 1..12 -> % return
  ytd: number;
}

export function computeMonthlyReturns(
  series: PerformancePoint[]
): MonthlyReturnRow[] {
  if (series.length === 0) return [];

  // Map year-month -> last point in that month
  const byMonth = new Map<string, PerformancePoint>();
  for (const pt of series) {
    byMonth.set(pt.date.slice(0, 7), pt);
  }
  const keys = Array.from(byMonth.keys()).sort();
  const yearsMap = new Map<number, MonthlyReturnRow>();

  let prevFactor = 1.0;
  for (const key of keys) {
    const pt = byMonth.get(key)!;
    const year = Number(key.slice(0, 4));
    const month = Number(key.slice(5, 7));
    const currFactor = 1 + pt.twr_pct / 100;
    const mRet = ((currFactor / prevFactor) - 1) * 100;
    prevFactor = currFactor;

    if (!yearsMap.has(year)) {
      yearsMap.set(year, { year, months: {}, ytd: 0 });
    }
    yearsMap.get(year)!.months[month] = Number(mRet.toFixed(2));
  }

  for (const row of yearsMap.values()) {
    let f = 1.0;
    for (let m = 1; m <= 12; m++) {
      if (row.months[m] !== undefined) {
        f *= 1 + row.months[m] / 100;
      }
    }
    row.ytd = Number(((f - 1) * 100).toFixed(2));
  }

  return Array.from(yearsMap.values()).sort((a, b) => b.year - a.year);
}

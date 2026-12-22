export interface PerformanceMetadata {
  generated_at: string;
  base_nav: number;
  verified_days: number;
  latest_hash: string;
}

export interface PerformancePoint {
  date: string;
  nav_per_unit: number;
  twr_pct: number;
  core_twr_pct: number;
  satellite_twr_pct: number;
  vnindex_pct: number;
  fuevfvnd_pct: number;
  drawdown_pct: number;
  vnindex_drawdown_pct: number;
  fuevfvnd_drawdown_pct: number;
  prev_hash: string;
  hash: string;
}

export interface PerformanceData {
  metadata: PerformanceMetadata;
  series: PerformancePoint[];
}

export type Sleeve = 'CORE' | 'SATELLITE';

export interface HoldingItem {
  symbol: string;
  sleeve: Sleeve;
  sector: string;
  weight_pct: number;
  close_price: number;
  pnl_pct: number;
  day_change_pct: number;
}

export interface HoldingsData {
  as_of: string;
  cash_pct: number;
  sleeves: {
    core_pct: number;
    satellite_pct: number;
  };
  items: HoldingItem[];
}

export type TradeAction = 'BUY' | 'SELL' | string;

export interface TradeItem {
  date: string;
  symbol: string;
  action: TradeAction;
  sleeve: Sleeve;
  price: number;
  nav_impact_pct: number;
  fee_tax_pct: number;
}

export interface TradesData {
  items: TradeItem[];
}

export type TabId = 'overview' | 'holdings' | 'activity' | 'audit';
export type Timeframe = '1M' | '3M' | 'YTD' | '1Y' | 'ALL';

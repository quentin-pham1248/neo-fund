import { useEffect, useState } from 'react';
import { AlertTriangle, Loader2 } from 'lucide-react';
import type { HoldingsData, PerformanceData, TabId, TradesData } from './types';
import { Header } from './components/Header';
import { OverviewTab } from './components/OverviewTab';
import { HoldingsTab } from './components/HoldingsTab';
import { ActivityTab } from './components/ActivityTab';
import { AuditTab } from './components/AuditTab';

export default function App() {
  const [activeTab, setActiveTab] = useState<TabId>('overview');
  const [performance, setPerformance] = useState<PerformanceData | null>(null);
  const [holdings, setHoldings] = useState<HoldingsData | null>(null);
  const [trades, setTrades] = useState<TradesData | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;
    async function load() {
      try {
        const [perfRes, holdRes, tradeRes] = await Promise.all([
          fetch('./data/performance.json'),
          fetch('./data/holdings.json'),
          fetch('./data/trades.json'),
        ]);
        if (!perfRes.ok || !holdRes.ok || !tradeRes.ok) {
          throw new Error('Failed to load one or more audit JSON files from ./data/');
        }
        const [perfJson, holdJson, tradeJson] = await Promise.all([
          perfRes.json() as Promise<PerformanceData>,
          holdRes.json() as Promise<HoldingsData>,
          tradeRes.json() as Promise<TradesData>,
        ]);
        if (!cancelled) {
          setPerformance(perfJson);
          setHoldings(holdJson);
          setTrades(tradeJson);
        }
      } catch (err) {
        if (!cancelled) {
          setError(err instanceof Error ? err.message : 'Unknown error loading dashboard data');
        }
      } finally {
        if (!cancelled) setLoading(false);
      }
    }
    load();
    return () => {
      cancelled = true;
    };
  }, []);

  const asOfDate =
    holdings?.as_of ||
    performance?.series[performance.series.length - 1]?.date ||
    '';

  return (
    <div className="min-h-screen bg-white text-[#1f2328]">
      <Header
        activeTab={activeTab}
        onTabChange={setActiveTab}
        asOfDate={asOfDate}
        verifiedDays={performance?.metadata.verified_days ?? 0}
        totalDays={performance?.series.length ?? 0}
      />

      <main className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
        {loading && (
          <div className="flex flex-col items-center justify-center py-24 text-[#656d76]">
            <Loader2 className="h-8 w-8 animate-spin text-[#0969da]" />
            <p className="mt-3 text-sm">Loading verified audit data…</p>
          </div>
        )}

        {error && !loading && (
          <div className="rounded-md border border-[#ff8182]/60 bg-[#ffebe9] p-6 text-[#cf222e]">
            <div className="flex items-center gap-2 font-semibold">
              <AlertTriangle className="h-5 w-5 text-[#cf222e]" />
              Unable to load dashboard data
            </div>
            <p className="mt-2 text-sm text-[#cf222e]/90">{error}</p>
          </div>
        )}

        {!loading && !error && performance && holdings && trades && (
          <>
            {activeTab === 'overview' && <OverviewTab data={performance} />}
            {activeTab === 'holdings' && <HoldingsTab data={holdings} />}
            {activeTab === 'activity' && <ActivityTab data={trades} />}
            {activeTab === 'audit' && <AuditTab performance={performance} />}
          </>
        )}
      </main>

      <footer className="border-t border-[#d8dee4] bg-[#f6f8fa] py-6 text-center text-xs text-[#656d76]">
        neo-fund public track record • Privacy-preserving unitized reporting • Verified via SHA-256 hash-chain
      </footer>
    </div>
  );
}

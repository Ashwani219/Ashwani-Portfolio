"use client";

import { useEffect, useRef, useState } from "react";

const quoteLinks = [
  { label: "Nifty 50 (NSE)", href: "https://www.tradingview.com/symbols/NSE-NIFTY/" },
  { label: "Bank Nifty (NSE)", href: "https://www.tradingview.com/symbols/NSE-BANKNIFTY/" },
  { label: "Sensex (BSE)", href: "https://www.tradingview.com/symbols/BSE-SENSEX/" },
  { label: "Gold futures (MCX, INR)", href: "https://www.tradingview.com/symbols/MCX-GOLD1!/" },
  { label: "USD/INR", href: "https://www.tradingview.com/symbols/USDINR/" },
];

export function MarketSnapshot() {
  const widget = useRef<HTMLDivElement>(null);
  const [enabled, setEnabled] = useState(false);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    const host = widget.current;
    if (!host || !enabled) return;
    const slot = document.createElement("div");
    slot.className = "tradingview-widget-container__widget";
    const script = document.createElement("script");
    script.src = "https://s3.tradingview.com/external-embedding/embed-widget-market-overview.js";
    script.async = true;
    script.textContent = JSON.stringify({
      colorTheme: "dark",
      dateRange: "1M",
      locale: "en",
      isTransparent: true,
      width: "100%",
      height: "350",
      showChart: false,
      showSymbolLogo: true,
      tabs: [{ title: "Reference quotes", symbols: [
        { s: "BSE:SENSEX", d: "Sensex (BSE)" },
        { s: "OANDA:XAUUSD", d: "Spot gold (USD, OANDA)" },
      ] }],
    });
    script.onerror = () => setFailed(true);
    host.replaceChildren(slot, script);
    return () => host.replaceChildren();
  }, [enabled]);

  return (
    <section id="markets" className="mx-auto max-w-7xl scroll-mt-24 px-4 py-8 sm:px-6 lg:px-8">
      <div className="fin-card rounded-xl border border-[#1e293b] p-5 sm:p-7">
        <h2 className="text-xl font-bold text-white sm:text-2xl">Market Reference</h2>
        <p className="mt-2 max-w-3xl text-sm leading-relaxed text-slate-400">
          TradingView quotes update from the provider and may be delayed or end of day. Use the direct links for NSE, MCX, and exact contract details. Spot gold in USD is not MCX gold futures in INR.
        </p>
        <ul className="mt-4 flex flex-wrap gap-3 text-sm">
          {quoteLinks.map(({ label, href }) => (
            <li key={label}>
              <a href={href} target="_blank" rel="noopener noreferrer" className="inline-block rounded-md border border-slate-700 px-3 py-2 text-cyan-300 hover:border-cyan-400 focus-visible:outline-2 focus-visible:outline-cyan-400">{label}</a>
            </li>
          ))}
        </ul>
        {!enabled && (
          <button type="button" onClick={() => setEnabled(true)} className="mt-4 rounded-md border border-slate-600 px-3 py-2 text-sm text-slate-200 hover:border-cyan-400">
            Load TradingView quotes
          </button>
        )}
        {enabled && (
          <div className="mt-4">
            <div ref={widget} className="tradingview-widget-container" aria-label="TradingView market quotes" />
            <p className="tradingview-widget-copyright text-sm text-slate-400">
              <a href="https://www.tradingview.com/markets/" target="_blank" rel="noopener noreferrer" className="text-cyan-300">Market data by TradingView</a>
            </p>
            {failed && <p className="mt-2 text-sm text-slate-300" role="status">Quotes could not load here. Use the direct links above.</p>}
          </div>
        )}
      </div>
    </section>
  );
}

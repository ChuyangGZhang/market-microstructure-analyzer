"use client";
import { useState } from "react";
import OrderBookViz from "@/components/OrderBookViz";
import MetricsDashboard from "@/components/MetricsDashboard";

export default function Home() {
  const [symbol, setSymbol] = useState("AAPL");

  return (
    <div className="max-w-7xl mx-auto p-6">
      <header className="mb-8 flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">📈 Market Microstructure Analyzer</h1>
          <p className="text-gray-600 mt-2">Real-time order book analysis and liquidity metrics</p>
        </div>
        <input
          value={symbol}
          onChange={(e) => setSymbol(e.target.value.toUpperCase())}
          className="border rounded-lg px-4 py-2 w-32 text-center font-mono text-lg"
          placeholder="Symbol"
        />
      </header>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <OrderBookViz symbol={symbol} />
        <MetricsDashboard symbol={symbol} />
      </div>
    </div>
  );
}

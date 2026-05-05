"use client";

const MOCK_METRICS = [
  { label: "Bid-Ask Spread", value: "—" },
  { label: "VWAP", value: "—" },
  { label: "Order Imbalance", value: "—" },
  { label: "Kyle's Lambda", value: "—" },
  { label: "Amihud Illiquidity", value: "—" },
  { label: "Roll Spread", value: "—" },
];

export default function MetricsDashboard({ symbol }: { symbol: string }) {
  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h2 className="text-xl font-semibold mb-4">Microstructure Metrics — {symbol}</h2>
      <div className="grid grid-cols-2 gap-4">
        {MOCK_METRICS.map((m) => (
          <div key={m.label} className="border rounded-lg p-4">
            <p className="text-sm text-gray-500">{m.label}</p>
            <p className="text-2xl font-bold mt-1">{m.value}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

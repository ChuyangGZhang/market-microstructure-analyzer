"use client";

export default function OrderBookViz({ symbol }: { symbol: string }) {
  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h2 className="text-xl font-semibold mb-4">Order Book — {symbol}</h2>
      <div className="grid grid-cols-2 gap-4">
        <div>
          <h3 className="text-sm font-medium text-green-600 mb-2">Bids</h3>
          <div className="text-gray-400 text-center py-8">Connect to live feed</div>
        </div>
        <div>
          <h3 className="text-sm font-medium text-red-600 mb-2">Asks</h3>
          <div className="text-gray-400 text-center py-8">Connect to live feed</div>
        </div>
      </div>
    </div>
  );
}

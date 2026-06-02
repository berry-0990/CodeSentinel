import {
  Area,
  AreaChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'

function RiskTrendChart({ latestScore }) {
  const data = [
    { scan: 'S-3', score: Math.max(5, latestScore - 18) },
    { scan: 'S-2', score: Math.max(5, latestScore - 9) },
    { scan: 'S-1', score: Math.max(5, latestScore - 4) },
    { scan: 'Now', score: latestScore || 0 },
  ]

  return (
    <div className="glass-panel h-72 p-4">
      <p className="mb-3 text-sm font-semibold text-slate-200">
        Repository Risk Trajectory
      </p>
      <ResponsiveContainer width="100%" height="90%">
        <AreaChart data={data}>
          <defs>
            <linearGradient id="riskGradient" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor="#a855f7" stopOpacity={0.8} />
              <stop offset="95%" stopColor="#a855f7" stopOpacity={0.1} />
            </linearGradient>
          </defs>
          <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
          <XAxis dataKey="scan" stroke="#94a3b8" />
          <YAxis stroke="#94a3b8" />
          <Tooltip
            contentStyle={{
              background: '#020617',
              border: '1px solid rgba(168,85,247,.4)',
              borderRadius: '0.75rem',
            }}
          />
          <Area
            type="monotone"
            dataKey="score"
            stroke="#a855f7"
            fill="url(#riskGradient)"
            strokeWidth={3}
          />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  )
}

export default RiskTrendChart

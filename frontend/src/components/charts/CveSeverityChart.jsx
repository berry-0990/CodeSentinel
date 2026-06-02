import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'

function CveSeverityChart({ distribution }) {
  const chartData = Object.entries(distribution || {}).map(([severity, count]) => ({
    severity: severity.toUpperCase(),
    count,
  }))

  return (
    <div className="glass-panel h-72 p-4">
      <p className="mb-3 text-sm font-semibold text-slate-200">
        CVE Severity Distribution
      </p>
      <ResponsiveContainer width="100%" height="90%">
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
          <XAxis dataKey="severity" stroke="#94a3b8" />
          <YAxis stroke="#94a3b8" />
          <Tooltip
            contentStyle={{
              background: '#020617',
              border: '1px solid rgba(34,211,238,.4)',
              borderRadius: '0.75rem',
            }}
          />
          <Bar dataKey="count" fill="#22d3ee" radius={[8, 8, 0, 0]} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}

export default CveSeverityChart

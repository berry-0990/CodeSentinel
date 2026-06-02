import { motion } from 'framer-motion'

function MetricCard({ label, value, hint, color = 'cyan' }) {
  const colorMap = {
    cyan: 'border-cyan-400/40 text-cyan-300',
    magenta: 'border-fuchsia-400/40 text-fuchsia-300',
    violet: 'border-violet-400/40 text-violet-300',
    green: 'border-emerald-400/40 text-emerald-300',
    rose: 'border-rose-400/40 text-rose-300',
  }

  return (
    <motion.div
      className={`glass-panel border p-4 ${colorMap[color] || colorMap.cyan}`}
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.25 }}
    >
      <p className="text-xs uppercase tracking-wide text-slate-400">{label}</p>
      <p className="mt-2 text-2xl font-bold">{value}</p>
      <p className="mt-2 text-xs text-slate-400">{hint}</p>
    </motion.div>
  )
}

export default MetricCard

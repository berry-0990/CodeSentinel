import { LogOut, ShieldAlert } from 'lucide-react'
import { motion } from 'framer-motion'

function Navbar({ user, onLogout }) {
  return (
    <motion.header
      className="glass-panel mb-6 flex flex-wrap items-center justify-between gap-4 px-5 py-4"
      initial={{ opacity: 0, y: -12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.35 }}
    >
      <div className="flex items-center gap-3">
        <div className="rounded-lg border border-cyan-400/40 bg-cyan-500/10 p-2">
          <ShieldAlert className="h-5 w-5 text-cyan-300" />
        </div>
        <div>
          <p className="text-lg font-semibold neon-heading">CodeSentinel</p>
          <p className="text-xs text-slate-300">
            AI-powered secure coding intelligence
          </p>
        </div>
      </div>
      <div className="flex items-center gap-3">
        <div className="rounded-xl border border-slate-700 bg-slate-900/60 px-3 py-2 text-xs text-slate-300">
          {user?.full_name}
        </div>
        <button
          type="button"
          className="inline-flex items-center gap-2 rounded-xl border border-rose-400/60 bg-rose-500/10 px-4 py-2 text-xs font-medium text-rose-200 transition hover:bg-rose-500/20"
          onClick={onLogout}
        >
          <LogOut className="h-4 w-4" />
          Logout
        </button>
      </div>
    </motion.header>
  )
}

export default Navbar

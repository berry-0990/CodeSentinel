import { AlertTriangle } from 'lucide-react'

const severityBadge = {
  critical: 'bg-rose-500/20 text-rose-200 border-rose-400/60',
  high: 'bg-orange-500/20 text-orange-200 border-orange-400/60',
  medium: 'bg-amber-500/20 text-amber-200 border-amber-400/60',
  low: 'bg-emerald-500/20 text-emerald-200 border-emerald-400/60',
}

function FindingList({ findings, selectedFindingId, onSelect }) {
  if (!findings?.length) {
    return (
      <div className="glass-panel p-4 text-sm text-slate-300">
        No findings yet. Run a repository scan to populate this panel.
      </div>
    )
  }

  return (
    <div className="glass-panel max-h-[420px] overflow-y-auto p-3">
      <p className="mb-3 text-sm font-semibold text-slate-200">
        Vulnerability Findings
      </p>
      <div className="space-y-2">
        {findings.map((finding) => (
          <button
            key={finding.id}
            type="button"
            className={`w-full rounded-xl border px-3 py-3 text-left transition ${
              selectedFindingId === finding.id
                ? 'border-cyan-300 bg-cyan-500/10'
                : 'border-slate-700 bg-slate-900/40 hover:border-slate-500'
            }`}
            onClick={() => onSelect(finding)}
          >
            <div className="flex items-start justify-between gap-3">
              <div>
                <p className="text-sm font-medium text-slate-100">{finding.title}</p>
                <p className="mt-1 text-xs text-slate-400">{finding.file_path}</p>
              </div>
              <span
                className={`rounded-full border px-2 py-1 text-[10px] uppercase ${severityBadge[finding.severity]}`}
              >
                {finding.severity}
              </span>
            </div>
            <div className="mt-2 flex items-center gap-2 text-xs text-slate-400">
              <AlertTriangle className="h-3 w-3" />
              {finding.owasp}
            </div>
          </button>
        ))}
      </div>
    </div>
  )
}

export default FindingList

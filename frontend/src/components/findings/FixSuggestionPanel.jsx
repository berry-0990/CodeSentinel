function FixSuggestionPanel({ finding }) {
  return (
    <div className="glass-panel h-full p-4">
      <p className="text-sm font-semibold text-slate-200">Secure Fix Suggestions</p>
      {!finding ? (
        <p className="mt-4 text-sm text-slate-400">
          Select a vulnerability finding to inspect AI-generated remediation details.
        </p>
      ) : (
        <div className="mt-4 space-y-4">
          <div>
            <p className="text-xs uppercase tracking-wide text-slate-400">Finding</p>
            <p className="mt-1 text-sm text-slate-100">{finding.title}</p>
          </div>
          <div>
            <p className="text-xs uppercase tracking-wide text-slate-400">Code Snippet</p>
            <pre className="mt-2 overflow-x-auto rounded-xl border border-slate-700 bg-slate-950/70 p-3 text-xs text-cyan-200">
              {finding.code_snippet}
            </pre>
          </div>
          <div>
            <p className="text-xs uppercase tracking-wide text-slate-400">Recommended Fix</p>
            <p className="mt-2 rounded-xl border border-emerald-400/30 bg-emerald-500/10 p-3 text-sm text-emerald-100">
              {finding.fix_suggestion}
            </p>
          </div>
          <div className="text-xs text-slate-400">
            AI confidence: {(finding.ai_confidence * 100).toFixed(1)}%
          </div>
        </div>
      )}
    </div>
  )
}

export default FixSuggestionPanel

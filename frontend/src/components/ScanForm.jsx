import { useEffect, useState } from 'react'

function ScanForm({ repositories, onScan, loading }) {
  const [repoUrl, setRepoUrl] = useState(
    repositories?.[0]?.repo_url || 'https://github.com/acme-security/vuln-shop'
  )
  const [prNumber, setPrNumber] = useState('')

  useEffect(() => {
    if (repositories?.length) {
      setRepoUrl((current) => current || repositories[0].repo_url)
    }
  }, [repositories])

  const submitScan = async (event) => {
    event.preventDefault()
    const payload = { repo_url: repoUrl.trim() }
    if (prNumber) {
      payload.pr_number = Number(prNumber)
    }
    await onScan(payload)
  }

  return (
    <form className="glass-panel space-y-3 p-4" onSubmit={submitScan}>
      <p className="text-sm font-semibold text-slate-200">Repository / PR Scanner</p>

      <div className="space-y-1">
        <label className="text-xs text-slate-400" htmlFor="repo-url">
          GitHub Repository URL
        </label>
        <input
          id="repo-url"
          className="input-field"
          value={repoUrl}
          onChange={(event) => setRepoUrl(event.target.value)}
          required
          placeholder="https://github.com/owner/repository"
        />
      </div>

      <div className="space-y-1">
        <label className="text-xs text-slate-400" htmlFor="pr-number">
          Pull Request Number (optional)
        </label>
        <input
          id="pr-number"
          type="number"
          min="1"
          className="input-field"
          value={prNumber}
          onChange={(event) => setPrNumber(event.target.value)}
          placeholder="e.g. 42"
        />
      </div>

      <div className="rounded-xl border border-slate-700 bg-slate-900/50 p-3">
        <p className="text-xs text-slate-400">Sample repositories</p>
        <div className="mt-2 flex flex-wrap gap-2">
          {repositories?.map((repo) => (
            <button
              key={`${repo.owner}/${repo.repo}`}
              type="button"
              className="rounded-lg border border-cyan-400/50 bg-cyan-500/10 px-2 py-1 text-[11px] text-cyan-200 transition hover:bg-cyan-500/20"
              onClick={() => setRepoUrl(repo.repo_url)}
            >
              {repo.owner}/{repo.repo}
            </button>
          ))}
        </div>
      </div>

      <button type="submit" className="btn-primary w-full" disabled={loading}>
        {loading ? 'Scanning repository...' : 'Run Security Scan'}
      </button>
    </form>
  )
}

export default ScanForm

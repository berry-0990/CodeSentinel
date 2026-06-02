import { motion } from 'framer-motion'
import { useEffect, useMemo, useState } from 'react'

import apiClient from '../api/client'
import MetricCard from '../components/cards/MetricCard'
import CveSeverityChart from '../components/charts/CveSeverityChart'
import RiskTrendChart from '../components/charts/RiskTrendChart'
import FindingList from '../components/findings/FindingList'
import FixSuggestionPanel from '../components/findings/FixSuggestionPanel'
import Navbar from '../components/layout/Navbar'
import ScanForm from '../components/ScanForm'
import { useAuth } from '../context/AuthContext'

function DashboardPage() {
  const { user, logout } = useAuth()
  const [repositories, setRepositories] = useState([])
  const [scanData, setScanData] = useState(null)
  const [selectedFinding, setSelectedFinding] = useState(null)
  const [cveData, setCveData] = useState({
    severity_distribution: {
      critical: 0,
      high: 0,
      medium: 0,
      low: 0,
      unknown: 0,
    },
    items: [],
    source: 'loading',
  })
  const [loading, setLoading] = useState(false)
  const [bootstrapping, setBootstrapping] = useState(true)
  const [error, setError] = useState('')

  const loadInitialData = async () => {
    setBootstrapping(true)
    setError('')
    try {
      const [reposResponse, sampleResponse, cveResponse] = await Promise.all([
        apiClient.get('/scan/repositories'),
        apiClient.get('/scan/sample'),
        apiClient.get('/cves/dashboard'),
      ])
      setRepositories(reposResponse.data)
      setScanData(sampleResponse.data)
      setSelectedFinding(sampleResponse.data.findings?.[0] || null)
      setCveData(cveResponse.data)
    } catch {
      setError('Unable to load dashboard data from backend services.')
    } finally {
      setBootstrapping(false)
    }
  }

  useEffect(() => {
    loadInitialData()
  }, [])

  const runScan = async (payload) => {
    setLoading(true)
    setError('')
    try {
      const response = await apiClient.post('/scan/repository', payload)
      setScanData(response.data)
      setSelectedFinding(response.data.findings?.[0] || null)
    } catch (err) {
      setError(
        err?.response?.data?.detail ||
          'Scan request failed. Verify repository URL and try again.'
      )
    } finally {
      setLoading(false)
    }
  }

  const metrics = useMemo(() => {
    const findings = scanData?.findings || []
    const criticalCount = findings.filter((item) => item.severity === 'critical').length
    const highCount = findings.filter((item) => item.severity === 'high').length
    return [
      {
        label: 'Risk Score',
        value: scanData?.risk?.final_score?.toFixed(1) || '0.0',
        hint: `Security grade ${scanData?.risk?.grade || '-'}`,
        color: scanData?.risk?.final_score > 70 ? 'rose' : 'green',
      },
      {
        label: 'Findings',
        value: findings.length,
        hint: `${criticalCount} critical / ${highCount} high`,
        color: 'magenta',
      },
      {
        label: 'Scanned Files',
        value: scanData?.total_files || 0,
        hint: 'Repository/PR source files analyzed',
        color: 'cyan',
      },
      {
        label: 'CVE Feed',
        value: cveData?.items?.length || 0,
        hint: `Source: ${cveData?.source || 'n/a'}`,
        color: 'violet',
      },
    ]
  }, [scanData, cveData])

  if (bootstrapping) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <div className="glass-panel px-6 py-4 text-cyan-300">
          Loading cyber defense console...
        </div>
      </div>
    )
  }

  return (
    <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
      <Navbar user={user} onLogout={logout} />

      {error ? (
        <div className="mb-4 rounded-xl border border-rose-400/40 bg-rose-500/10 px-4 py-3 text-sm text-rose-200">
          {error}
        </div>
      ) : null}

      <div className="grid gap-4 lg:grid-cols-4">
        {metrics.map((metric) => (
          <MetricCard key={metric.label} {...metric} />
        ))}
      </div>

      <div className="mt-6 grid gap-6 xl:grid-cols-3">
        <motion.div
          className="space-y-4 xl:col-span-1"
          initial={{ opacity: 0, x: -16 }}
          animate={{ opacity: 1, x: 0 }}
        >
          <ScanForm repositories={repositories} onScan={runScan} loading={loading} />
          <div className="glass-panel p-4">
            <p className="text-sm font-semibold text-slate-200">OWASP Coverage</p>
            <div className="mt-3 space-y-2">
              {scanData?.owasp_summary?.length ? (
                scanData.owasp_summary.map((item) => (
                  <div
                    key={item.category}
                    className="rounded-xl border border-slate-700 bg-slate-900/50 p-3"
                  >
                    <p className="text-xs text-slate-200">{item.category}</p>
                    <p className="mt-1 text-xs text-slate-400">
                      Matched rules: {item.matched_rules} · High findings:{' '}
                      {item.high_findings}
                    </p>
                  </div>
                ))
              ) : (
                <p className="text-xs text-slate-400">No OWASP findings available.</p>
              )}
            </div>
          </div>
        </motion.div>

        <motion.div
          className="grid gap-4 xl:col-span-2 xl:grid-cols-2"
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <CveSeverityChart distribution={cveData?.severity_distribution || {}} />
          <RiskTrendChart latestScore={scanData?.risk?.final_score || 0} />
          <FindingList
            findings={scanData?.findings || []}
            selectedFindingId={selectedFinding?.id}
            onSelect={setSelectedFinding}
          />
          <FixSuggestionPanel finding={selectedFinding} />
        </motion.div>
      </div>

      <div className="mt-6 glass-panel p-4">
        <p className="text-sm font-semibold text-slate-200">AI Security Summary</p>
        <p className="mt-2 text-sm text-slate-300">
          {scanData?.ai_summary || 'Run a scan to generate model-backed summary insights.'}
        </p>
      </div>

      <div className="mt-6 glass-panel p-4">
        <p className="text-sm font-semibold text-slate-200">Demo Security Reports</p>
        <div className="mt-3 space-y-2">
          {(cveData?.items || []).slice(0, 4).map((item) => (
            <div
              key={item.id}
              className="rounded-xl border border-slate-700 bg-slate-900/40 p-3"
            >
              <p className="text-xs text-cyan-200">{item.id}</p>
              <p className="mt-1 text-sm text-slate-200">{item.description}</p>
              <p className="mt-1 text-xs text-slate-400">
                Severity: {item.severity?.toUpperCase?.() || 'UNKNOWN'} · Published:{' '}
                {item.published ? new Date(item.published).toLocaleDateString() : 'n/a'}
              </p>
            </div>
          ))}
          {!cveData?.items?.length ? (
            <p className="text-xs text-slate-400">No CVE report entries available.</p>
          ) : null}
        </div>
      </div>
    </div>
  )
}

export default DashboardPage

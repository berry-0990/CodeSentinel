import { motion } from 'framer-motion'
import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'

import { useAuth } from '../context/AuthContext'

function LoginPage() {
  const navigate = useNavigate()
  const { login } = useAuth()
  const [email, setEmail] = useState('admin@codesentinel.dev')
  const [password, setPassword] = useState('Sentinel@123')
  const [error, setError] = useState('')
  const [submitting, setSubmitting] = useState(false)

  const handleSubmit = async (event) => {
    event.preventDefault()
    setError('')
    setSubmitting(true)
    try {
      await login(email, password)
      navigate('/', { replace: true })
    } catch (err) {
      setError(err?.response?.data?.detail || 'Login failed. Please try again.')
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center p-4">
      <motion.div
        className="glass-panel w-full max-w-md p-6"
        initial={{ opacity: 0, y: 18 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <h1 className="text-2xl font-bold neon-heading">CodeSentinel Access</h1>
        <p className="mt-2 text-sm text-slate-300">
          Enter your credentials to access the security command center.
        </p>
        <form className="mt-6 space-y-3" onSubmit={handleSubmit}>
          <div>
            <label htmlFor="email" className="mb-1 block text-xs text-slate-400">
              Email
            </label>
            <input
              id="email"
              className="input-field"
              type="email"
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              required
            />
          </div>
          <div>
            <label htmlFor="password" className="mb-1 block text-xs text-slate-400">
              Password
            </label>
            <input
              id="password"
              className="input-field"
              type="password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              required
            />
          </div>
          {error ? <p className="text-xs text-rose-300">{error}</p> : null}
          <button type="submit" className="btn-primary w-full" disabled={submitting}>
            {submitting ? 'Authenticating...' : 'Sign In'}
          </button>
          <p className="text-center text-xs text-slate-400">
            New to CodeSentinel?{' '}
            <Link className="text-cyan-300 hover:underline" to="/register">
              Create account
            </Link>
          </p>
        </form>
      </motion.div>
    </div>
  )
}

export default LoginPage

import { motion } from 'framer-motion'
import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'

import { useAuth } from '../context/AuthContext'

function RegisterPage() {
  const navigate = useNavigate()
  const { register } = useAuth()
  const [form, setForm] = useState({
    full_name: '',
    email: '',
    password: '',
  })
  const [error, setError] = useState('')
  const [submitting, setSubmitting] = useState(false)

  const updateField = (key, value) => {
    setForm((current) => ({ ...current, [key]: value }))
  }

  const handleSubmit = async (event) => {
    event.preventDefault()
    setError('')
    setSubmitting(true)
    try {
      await register(form)
      navigate('/', { replace: true })
    } catch (err) {
      setError(err?.response?.data?.detail || 'Registration failed.')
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
        <h1 className="text-2xl font-bold neon-heading">Create Secure Workspace</h1>
        <p className="mt-2 text-sm text-slate-300">
          Register an account to start scanning repositories and pull requests.
        </p>
        <form className="mt-6 space-y-3" onSubmit={handleSubmit}>
          <div>
            <label className="mb-1 block text-xs text-slate-400" htmlFor="name">
              Full Name
            </label>
            <input
              id="name"
              className="input-field"
              value={form.full_name}
              onChange={(event) => updateField('full_name', event.target.value)}
              required
              minLength={2}
            />
          </div>
          <div>
            <label className="mb-1 block text-xs text-slate-400" htmlFor="email">
              Email
            </label>
            <input
              id="email"
              type="email"
              className="input-field"
              value={form.email}
              onChange={(event) => updateField('email', event.target.value)}
              required
            />
          </div>
          <div>
            <label className="mb-1 block text-xs text-slate-400" htmlFor="password">
              Password
            </label>
            <input
              id="password"
              type="password"
              className="input-field"
              value={form.password}
              onChange={(event) => updateField('password', event.target.value)}
              required
              minLength={8}
            />
          </div>
          {error ? <p className="text-xs text-rose-300">{error}</p> : null}
          <button className="btn-primary w-full" type="submit" disabled={submitting}>
            {submitting ? 'Creating account...' : 'Create Account'}
          </button>
          <p className="text-center text-xs text-slate-400">
            Already have access?{' '}
            <Link className="text-cyan-300 hover:underline" to="/login">
              Sign in
            </Link>
          </p>
        </form>
      </motion.div>
    </div>
  )
}

export default RegisterPage

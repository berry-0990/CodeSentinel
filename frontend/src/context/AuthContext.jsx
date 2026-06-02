import { createContext, useContext, useEffect, useMemo, useState } from 'react'

import apiClient from '../api/client'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  const bootstrap = async () => {
    const token = localStorage.getItem('codesentinel_token')
    if (!token) {
      setLoading(false)
      return
    }
    try {
      const response = await apiClient.get('/auth/me')
      setUser(response.data)
    } catch {
      localStorage.removeItem('codesentinel_token')
      setUser(null)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    bootstrap()
  }, [])

  const login = async (email, password) => {
    const response = await apiClient.post('/auth/login', { email, password })
    localStorage.setItem('codesentinel_token', response.data.access_token)
    setUser(response.data.user)
    return response.data.user
  }

  const register = async (payload) => {
    await apiClient.post('/auth/register', payload)
    return login(payload.email, payload.password)
  }

  const logout = () => {
    localStorage.removeItem('codesentinel_token')
    setUser(null)
  }

  const value = useMemo(
    () => ({
      user,
      loading,
      login,
      logout,
      register,
    }),
    [user, loading]
  )

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider')
  }
  return context
}

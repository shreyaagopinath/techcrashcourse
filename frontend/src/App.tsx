import { useState } from 'react'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { ExpenseList } from './components/ExpenseList'
import { ExpenseForm } from './components/ExpenseForm'
import axios from 'axios'

const queryClient = new QueryClient()

function App() {
  const [token, setToken] = useState('')
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')

  const login = async () => {
    try {
      const res = await axios.post('http://localhost:8000/token',
        new URLSearchParams({ username, password }),
        { headers: { 'Content-Type': 'application/x-www-form-urlencoded' } }
      )
      setToken(res.data.access_token)
    } catch {
      setError('Invalid username or password')
    }
  }

  if (!token) {
    return (
      <div className="min-h-screen bg-gray-100 flex items-center justify-center">
        <div className="bg-white p-8 rounded-lg shadow w-80">
          <h1 className="text-2xl font-bold text-purple-600 mb-6">Login</h1>
          {error && <p className="text-red-500 mb-3">{error}</p>}
          <input
            className="border rounded p-2 w-full mb-3"
            placeholder="Username"
            value={username}
            onChange={e => setUsername(e.target.value)}
          />
          <input
            className="border rounded p-2 w-full mb-4"
            placeholder="Password"
            type="password"
            value={password}
            onChange={e => setPassword(e.target.value)}
          />
          <button
            onClick={login}
            className="bg-purple-600 text-white w-full py-2 rounded hover:bg-purple-700"
          >
            Login
          </button>
        </div>
      </div>
    )
  }

  return (
    <QueryClientProvider client={queryClient}>
      <div className="min-h-screen bg-gray-100 p-6">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-bold text-purple-600">Expense Tracker</h1>
          <button
            onClick={() => setToken('')}
            className="text-gray-500 hover:text-gray-700"
          >
            Logout
          </button>
        </div>
        <ExpenseForm token={token} />
        <ExpenseList token={token} />
      </div>
    </QueryClientProvider>
  )
}

export default App
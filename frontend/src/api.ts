import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000',
})

export type Expense = {
  id: number
  description: string
  amount: number
  date: string
}

export function getExpenses(token: string) {
  return api.get<Expense[]>('/expenses', {
    headers: { Authorization: `Bearer ${token}` }
  }).then(r => r.data)
}

export function createExpense(token: string, data: Omit<Expense, 'id'>) {
  return api.post<Expense>('/expenses', data, {
    headers: { Authorization: `Bearer ${token}` }
  }).then(r => r.data)
}

export function deleteExpense(token: string, id: number) {
  return api.delete(`/expenses/${id}`, {
    headers: { Authorization: `Bearer ${token}` }
  })
}
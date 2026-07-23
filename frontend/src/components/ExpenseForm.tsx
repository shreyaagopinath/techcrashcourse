import { useState } from 'react'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { createExpense } from '../api'

type Props = {
  token: string
}

export function ExpenseForm({ token }: Props) {
  const queryClient = useQueryClient()
  const [description, setDescription] = useState('')
  const [amount, setAmount] = useState('')
  const [date, setDate] = useState('')

  const createMutation = useMutation({
    mutationFn: () => createExpense(token, {
      description,
      amount: parseFloat(amount),
      date,
    }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['expenses'] })
      setDescription('')
      setAmount('')
      setDate('')
    },
  })

  return (
    <div className="bg-white p-4 rounded-lg shadow mb-4">
      <h2 className="font-bold text-lg mb-3">Add Expense</h2>
      <div className="flex gap-2 flex-wrap">
        <input
          className="border rounded p-2 flex-1"
          placeholder="Description"
          value={description}
          onChange={e => setDescription(e.target.value)}
        />
        <input
          className="border rounded p-2 w-28"
          placeholder="Amount"
          type="number"
          value={amount}
          onChange={e => setAmount(e.target.value)}
        />
        <input
          className="border rounded p-2 w-36"
          type="date"
          value={date}
          onChange={e => setDate(e.target.value)}
        />
        <button
          onClick={() => createMutation.mutate()}
          className="bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700"
        >
          Add
        </button>
      </div>
    </div>
  )
}
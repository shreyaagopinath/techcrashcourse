import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { getExpenses, deleteExpense, type Expense } from '../api'

type Props = {
  token: string
}

export function ExpenseList({ token }: Props) {
  const queryClient = useQueryClient()

  const { data: expenses, isLoading, error } = useQuery({
    queryKey: ['expenses'],
    queryFn: () => getExpenses(token),
  })

  const deleteMutation = useMutation({
    mutationFn: (id: number) => deleteExpense(token, id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['expenses'] })
    },
  })

  if (isLoading) return <p className="p-4">Loading...</p>
  if (error) return <p className="p-4 text-red-500">Failed to load expenses</p>

  return (
    <div className="space-y-2">
      {expenses?.map((expense: Expense) => (
        <div key={expense.id} className="flex justify-between items-center bg-white p-4 rounded-lg shadow">
          <div>
            <p className="font-medium">{expense.description}</p>
            <p className="text-sm text-gray-500">{expense.date}</p>
          </div>
          <div className="flex items-center gap-4">
            <span className="font-bold">${expense.amount.toFixed(2)}</span>
            <button
              onClick={() => deleteMutation.mutate(expense.id)}
              className="text-red-500 hover:text-red-700"
            >
              Delete
            </button>
          </div>
        </div>
      ))}
    </div>
  )
}
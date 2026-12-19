import Std

namespace Quantity

-- One successful atomic transition consumes one available use.
def run : Nat → Nat → Nat × Nat
  | n, 0 => (n, 0)
  | n, k + 1 =>
    let (left, used) := run n k
    if left = 0 then (0, used) else (left - 1, used + 1)

theorem exactCounts (n k : Nat) : run n k = (n - k, min n k) := by
  induction k with
  | zero => simp [run]
  | succ k ih =>
    rw [run, ih]
    simp only
    split <;> apply Prod.ext <;> simp only <;> omega

theorem conserved (n k : Nat) : (run n k).1 + (run n k).2 = n := by
  rw [exactCounts]
  simp only
  omega

theorem capacity (n k : Nat) : (run n k).2 ≤ n := by
  have := conserved n k
  omega

theorem nonvacuous : run 1 2 = (0, 1) := by decide

end Quantity

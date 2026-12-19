import Std

namespace Lifecycle

/-- Orders are keyed by a stable natural number. A hold includes the interval
    after Ordering commits and before Discount learns that result. -/
inductive Phase where
  | fresh | held | done | released
  deriving DecidableEq

structure Ledger where
  free : Nat
  pending : Nat
  done : Nat
  phase : Nat → Phase

def empty (n : Nat) : Ledger := ⟨n, 0, 0, fun _ => .fresh⟩

def hold (s : Ledger) (k : Nat) : Ledger :=
  if s.phase k = .fresh ∧ 0 < s.free then
    ⟨s.free - 1, s.pending + 1, s.done, fun j => if j = k then .held else s.phase j⟩
  else s

def finish (s : Ledger) (k : Nat) (ok : Bool) : Ledger :=
  if s.phase k = .held ∧ 0 < s.pending then
    ⟨if ok then s.free else s.free+1, s.pending-1, if ok then s.done+1 else s.done,
      fun j => if j = k then (if ok then .done else .released) else s.phase j⟩
  else s

inductive Reach (n : Nat) : Ledger → Prop where
  | start : Reach n (empty n)
  | reserve {s : Ledger} (k : Nat) : Reach n s → Reach n (hold s k)
  | resolve {s : Ledger} (k : Nat) (ok : Bool) : Reach n s → Reach n (finish s k ok)

/-- Every finite history of the available, held and confirmed transitions conserves uses. -/
theorem balance {n : Nat} {s : Ledger} (h : Reach n s) :
    s.free + s.pending + s.done = n := by
  induction h with
  | start => simp [empty]
  | reserve k _ ih =>
    unfold hold
    split
    · simp only
      omega
    · exact ih
  | resolve k ok _ ih =>
    unfold finish
    split
    · cases ok <;> simp <;> omega
    · exact ih

theorem reserveOnce (s : Ledger) (k : Nat) : hold (hold s k) k = hold s k := by
  unfold hold
  split <;> simp_all

theorem resolveOnce (s : Ledger) (k : Nat) (first again : Bool) :
    finish (finish s k first) k again = finish s k first := by
  unfold finish
  split <;> cases first <;> simp_all

theorem closedKey (s : Ledger) (k : Nat) (ok : Bool) (p : s.phase k = .held) :
    hold (finish s k ok) k = finish s k ok := by
  unfold finish
  split <;> cases ok <;> simp [hold, p]

inductive Action where
  | reserve (key : Nat)
  | resolve (key : Nat) (ok : Bool)

def step (s : Ledger) : Action → Ledger
  | .reserve j => hold s j
  | .resolve j ok => finish s j ok

theorem neverFreshAgain (s : Ledger) (k : Nat) (a : Action) (h : s.phase k ≠ .fresh) :
    (step s a).phase k ≠ .fresh := by
  cases a with
  | reserve j =>
    simp only [step, hold]
    split
    · by_cases e : k = j <;> simp [e, h]
    · exact h
  | resolve j ok =>
    simp only [step, finish]
    split
    · by_cases e : k = j <;> cases ok <;> simp [e, h]
    · exact h

/-- Once a reservation exists, no finite sequence of other operations or
    retries can enable another debit for this key, even after a release. -/
theorem noSecondHold (k : Nat) (actions : List Action) (s : Ledger) (h : s.phase k ≠ .fresh) :
    hold (actions.foldl step s) k = actions.foldl step s := by
  induction actions generalizing s with
  | nil => simp [hold, h]
  | cons a tail ih =>
    exact ih (step s a) (neverFreshAgain s k a h)

theorem examples :
    (finish (hold (empty 1) 3) 3 true).done = 1 ∧
    (finish (hold (empty 1) 3) 3 false).free = 1 ∧
    (hold (hold (empty 1) 3) 4).pending = 1 := by decide

end Lifecycle

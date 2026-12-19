/- Permission Epoch. Submission checks one selected row (#172).
   Issuance checks the task's orders and assumes a fresh ID (#174).
   Run with Lean 4.36.0 and -DwarningAsError=true.
   A single SQLite ledger belongs to one task. Identifiers are nonempty.
   Rejected commands leave the authority unchanged. Submission returns the
   updated order or none. Later authority events never clear its result. -/
namespace PermissionEpoch

inductive Phase where
  | inactive | active | revoked | closed
  deriving DecidableEq

structure Authority where
  task : String
  phase : Phase
  epoch : Nat
  action : String
  target : String

structure Request where
  task : String
  id : String
  worker : String
  epoch : Nat
  action : String
  target : String

structure Order extends Request where
  submitted : Bool

def grant (a : Authority) (action target : String) : Authority :=
  if a.phase = .closed then a
  else { a with phase := .active, epoch := a.epoch + 1, action, target }

def revoke (a : Authority) : Authority :=
  if a.phase = .active then { a with phase := .revoked, action := "", target := "" }
  else a

def close (a : Authority) : Authority :=
  { a with phase := .closed, action := "", target := "" }

inductive Event where
  | grant (action target : String)
  | revoke
  | close

def step (a : Authority) : Event → Authority
  | .grant action target => grant a action target
  | .revoke => revoke a
  | .close => close a

def afterEvents (a : Authority) (events : List Event) := events.foldl step a

def canIssue (a : Authority) (rows : List Order) (worker : String) : Bool :=
  decide (a.phase = .active) && !(rows.any fun o =>
    decide (o.worker = worker ∧ o.epoch = a.epoch ∧ o.submitted = false))

-- The fields captured on successful issue. The receiver selects the row by id.
def issue (a : Authority) (id worker : String) : Order :=
  { task := a.task, id, worker, epoch := a.epoch, action := a.action,
    target := a.target, submitted := false }

def canSubmit (a : Authority) (o : Order) (r : Request) : Bool :=
  decide (a.phase = .active ∧ r.task = a.task ∧ o.task = a.task ∧ r.id = o.id ∧
          r.worker = o.worker ∧
          o.epoch = a.epoch ∧ r.epoch = o.epoch ∧
          r.action = o.action ∧ o.action = a.action ∧
          r.target = o.target ∧ o.target = a.target ∧
          o.submitted = false)

def submit (a : Authority) (o : Order) (r : Request) : Option Order :=
  if canSubmit a o r then some { o with submitted := true } else none

-- No later authority event can roll a version back.
theorem epochBound (a : Authority) (events : List Event) :
    a.epoch ≤ (afterEvents a events).epoch := by
  induction events generalizing a with
  | nil => exact Nat.le_refl _
  | cons e es ih =>
    refine Nat.le_trans ?_ (ih (step a e))
    cases e <;> simp [step, grant, revoke, close, apply_ite Authority.epoch]
    split <;> simp

theorem L01_grantGrows (a : Authority) (action target : String) (h : a.phase ≠ .closed) :
    a.epoch < (grant a action target).epoch := by
  simp [grant, h]

theorem L02_stale (a : Authority) (o : Order) (r : Request) (h : o.epoch ≠ a.epoch) :
    submit a o r = none := by
  simp [submit, canSubmit, h]

-- The request is arbitrary, including one relabeled with the current epoch.
theorem L03_regrant (a : Authority) (id worker : String) (r : Request)
    (events : List Event) (h : a.phase = .active) :
    submit (afterEvents (grant (revoke a) a.action a.target) events)
      (issue a id worker) r = none := by
  apply L02_stale
  refine Nat.ne_of_lt (Nat.lt_of_lt_of_le ?_ (epochBound _ _))
  simp [issue, grant, revoke, h]

-- Keep the returned row for the second attempt, even if authority changes.
theorem L04_once (a b : Authority) (o accepted : Order) (r next : Request)
    (h : submit a o r = some accepted) :
    submit b accepted next = none := by
  unfold submit at h
  split at h <;> cases h
  simp [submit, canSubmit]

theorem L05_worker (a : Authority) (o : Order) (r : Request) (h : r.worker ≠ o.worker) :
    submit a o r = none := by
  simp [submit, canSubmit, h]

theorem L06_closed (a : Authority) (o : Order) (r : Request) (events : List Event) :
    submit (afterEvents (close a) events) o r = none := by
  have closed : (afterEvents (close a) events).phase = .closed := by
    induction events with
    | nil => rfl
    | cons e es ih => cases e <;> exact ih
  simp [submit, canSubmit, closed]

theorem L07_fresh (a : Authority) (id worker : String) (h : a.phase = .active) :
    let o := issue a id worker
    submit a o o.toRequest = some { o with submitted := true } := by
  simp [submit, canSubmit, issue, h]

-- A new grant starts above every stored epoch, including unanswered orders.
theorem L08_reissue (a : Authority) (rows : List Order) (worker action target : String)
    (h : a.phase ≠ .closed) (bound : ∀ o ∈ rows, o.epoch ≤ a.epoch) :
    canIssue (grant a action target) rows worker = true := by
  simp [canIssue, grant, h]
  intro o ho _ he
  exact False.elim ((Nat.ne_of_lt (Nat.lt_succ_of_le (bound o ho))) he)

theorem L09_duplicate (a : Authority) (rows : List Order) (o : Order)
    (mem : o ∈ rows) (current : o.epoch = a.epoch) (pending : o.submitted = false) :
    canIssue a rows o.worker = false := by
  simp [canIssue]
  exact fun _ => ⟨o, mem, rfl, current, pending⟩

theorem L10_completed (a : Authority) (rows : List Order) (o : Order) (worker : String) :
    canIssue a ({o with submitted := true} :: rows) worker = canIssue a rows worker := by
  simp [canIssue]

#print axioms L01_grantGrows
#print axioms L02_stale
#print axioms L03_regrant
#print axioms L04_once
#print axioms L05_worker
#print axioms L06_closed
#print axioms L07_fresh
#print axioms L08_reissue
#print axioms L09_duplicate
#print axioms L10_completed

end PermissionEpoch

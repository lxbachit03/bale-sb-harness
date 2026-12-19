Require Import Types.

Definition active (a : authority) :=
  match state a with Active => true | _ => false end.

Definition grant (a : authority) (act dst : nat) :=
  match state a with
  | Closed => a
  | _ => Auth (task a) Active (S (epoch a)) act dst
  end.

Definition revoke (a : authority) :=
  if active a then Auth (task a) Revoked (epoch a) 0 0 else a.

Fixpoint lookup (k : nat) (l : ledger) : option order :=
  match l with
  | [] => None
  | o :: rest => if Nat.eqb (key o) k then Some o else lookup k rest
  end.

Definition allowed (a : authority) (o : order) (q : request) :=
  active a && Nat.eqb (job q) (task a) && Nat.eqb (worker q) (owner o) &&
  Nat.eqb (stamp o) (version q) && Nat.eqb (version q) (epoch a) &&
  Nat.eqb (op o) (verb q) && Nat.eqb (verb q) (action a) &&
  Nat.eqb (dest o) (site q) && Nat.eqb (site q) (target a) &&
  match result o with None => true | Some _ => false end.

Definition can_submit (a : authority) (l : ledger) (q : request) :=
  match lookup (ref q) l with
  | None => false
  | Some o => allowed a o q
  end.

Definition write (l : ledger) (k value : nat) : ledger :=
  map (fun o => if Nat.eqb (key o) k then finish o value else o) l.

Definition submit (a : authority) (l : ledger) (q : request) (v : nat) :=
  if can_submit a l q then (true, write l (ref q) v) else (false, l).

Definition pending (a : authority) (who : nat) (o : order) :=
  Nat.eqb (owner o) who && Nat.eqb (stamp o) (epoch a) &&
  match result o with None => true | Some _ => false end.

Definition issue (a : authority) (l : ledger) (k who : nat) :=
  if active a && negb (existsb (pending a who) l) &&
     negb (existsb (Nat.eqb k) (map key l))
  then (true, Order k who (epoch a) (action a) (target a) None :: l)
  else (false, l).

(* The task is fixed by the chosen ledger. Each transition is sequential. *)
Definition step (a : authority) (l : ledger) (c : command) : bool * authority * ledger :=
  match c with
  | Grant act dst =>
      (match state a with Closed => false | _ => true end, grant a act dst, l)
  | Revoke => (active a, revoke a, l)
  | Close =>
      match state a with
      | Closed => (false, a, l)
      | _ => (true, Auth (task a) Closed (epoch a) 0 0, l)
      end
  | Issue k who => let '(ok, rows) := issue a l k who in (ok, a, rows)
  | CheckOrder q => (can_submit a l q, a, l)
  | Submit q v => let '(ok, rows) := submit a l q v in (ok, a, rows)
  end.

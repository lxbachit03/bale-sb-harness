From Stdlib Require Export List Bool PeanoNat.
Export ListNotations.
Set Implicit Arguments.

(* One task per ledger. Labels, UUIDs and result digests use separate
   equality-preserving codes. Scope code 0 is reserved for no scope. *)
Inductive phase := Inactive | Active | Revoked | Closed.

Record authority := Auth {
  task : nat; state : phase; epoch : nat; action : nat; target : nat
}.

Record order := Order {
  key : nat; owner : nat; stamp : nat; op : nat; dest : nat; result : option nat
}.

Record request := Request {
  job : nat; ref : nat; worker : nat; version : nat; verb : nat; site : nat
}.

Definition ledger := list order.
Definition unique (l : ledger) := NoDup (map key l).
Definition finish (o : order) (v : nat) :=
  Order (key o) (owner o) (stamp o) (op o) (dest o) (Some v).

Inductive command :=
| Grant (act dst : nat)
| Revoke
| Close
| Issue (id who : nat)
| CheckOrder (q : request)
| Submit (q : request) (value : nat).

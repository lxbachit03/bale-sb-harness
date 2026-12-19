From Stdlib Require Import ZArith Lia ExtrOcamlZInt.
Open Scope Z_scope.

(* u is a hundredth of the input value. t and cap are whole currency units.
   The returned discount is in ten-thousandths of one currency unit. *)
Definition norm (p : bool) (u : Z) :=
  if andb p (u <=? 100) then u * 100 else u.

Definition limit (cap raw : Z) :=
  if cap <=? 0 then raw else Z.min raw (cap * 10000).

Definition amount (p : bool) (u t cap : Z) :=
  limit cap (if p then t * norm p u else 100 * u).

Definition capped (cap raw d : Z) : Prop :=
  ((cap <= 0 \/ raw <= cap * 10000) /\ d = raw) \/
  (0 < cap /\ cap * 10000 < raw /\ d = cap * 10000).

Definition policy (p : bool) (u t cap d : Z) : Prop :=
  (p = true /\ u <= 100 /\ capped cap (100 * t * u) d) \/
  (p = true /\ 100 < u /\ capped cap (t * u) d) \/
  (p = false /\ capped cap (100 * u) d).

Lemma limit_iff cap raw d : limit cap raw = d <-> capped cap raw d.
Proof.
  unfold limit, capped. destruct (cap <=? 0) eqn:E.
  - apply Z.leb_le in E. lia.
  - apply Z.leb_gt in E. pose proof (Z.min_spec raw (cap * 10000)). lia.
Qed.

Theorem correct p u t cap d : amount p u t cap = d <-> policy p u t cap d.
Proof.
  unfold amount, policy, norm. rewrite limit_iff.
  destruct p; cbn [andb].
  - destruct (u <=? 100) eqn:E.
    + apply Z.leb_le in E. replace (t * (u * 100)) with (100 * t * u) by ring.
      intuition (try discriminate; lia).
    + apply Z.leb_gt in E. intuition (try discriminate; lia).
  - intuition discriminate.
Qed.

Theorem bounded p u t cap :
  0 <= t -> 0 <= u <= 10000 -> (p = false -> u <= t * 100) ->
  0 <= amount p u t cap <= t * 10000.
Proof.
  intros T U F. unfold amount.
  assert (H : 0 <= (if p then t * norm p u else 100 * u) <= t * 10000).
  { destruct p.
    - unfold norm. cbn [andb]. destruct (u <=? 100) eqn:E.
      + apply Z.leb_le in E. nia.
      + nia.
    - specialize (F eq_refl). lia. }
  unfold limit. destruct (cap <=? 0) eqn:E.
  - exact H.
  - apply Z.leb_gt in E. lia.
Qed.

Theorem boundary : amount true 100 200 0 = 2000000 /\ amount false 100 200 0 = 10000.
Proof. split; reflexivity. Qed.

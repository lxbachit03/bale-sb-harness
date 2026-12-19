Require Import Types Specification Implementation.

Lemma allowed_iff : forall a o q, allowed a o q = true <-> matches a o q.
Proof.
  intros a o q. unfold allowed, matches, active.
  rewrite !andb_true_iff, !Nat.eqb_eq.
  destruct (state a), (result o); intuition congruence.
Qed.

Lemma lookup_member : forall k l o, lookup k l = Some o -> In o l /\ key o = k.
Proof.
  intros k l. induction l as [|x xs IH]; intros o H; simpl in H.
  - discriminate.
  - destruct (Nat.eqb (key x) k) eqn:E.
    + inversion H; subst. split; [now left | now apply Nat.eqb_eq].
    + destruct (IH _ H) as [Hin Heq]. split; [now right | exact Heq].
Qed.

Lemma lookup_unique : forall l o, unique l -> In o l -> lookup (key o) l = Some o.
Proof.
  intros l o H. unfold unique in H. induction l as [|x xs IH]; intros Hin.
  - contradiction.
  - inversion H as [|? ? Hfresh Htail]; subst. simpl.
    destruct Hin as [-> | Hin].
    + now rewrite Nat.eqb_refl.
    + destruct (Nat.eqb (key x) (key o)) eqn:E.
      * apply Nat.eqb_eq in E. exfalso. apply Hfresh. rewrite E. now apply in_map.
      * now apply IH.
Qed.

Theorem R01_sound : forall a l q,
  can_submit a l q = true -> valid_submission a l q.
Proof.
  intros a l q. unfold can_submit.
  destruct (lookup (ref q) l) as [o|] eqn:E; [|discriminate].
  intros H. apply allowed_iff in H. apply lookup_member in E.
  exists o. tauto.
Qed.

Theorem R02_complete : forall a l q, unique l ->
  valid_submission a l q -> can_submit a l q = true.
Proof.
  intros a l q H [o [Hin [Hkey Hvalid]]].
  unfold can_submit. rewrite <- Hkey, (lookup_unique l o H Hin).
  now apply allowed_iff.
Qed.

Corollary submit_correct : forall a l q, unique l ->
  (can_submit a l q = true <-> valid_submission a l q).
Proof.
  intros a l q H. split; [apply R01_sound | now apply R02_complete].
Qed.

Theorem R03_rejected : forall a l q v,
  fst (submit a l q v) = false -> submit a l q v = (false, l).
Proof.
  intros a l q v. unfold submit. destruct (can_submit a l q); simpl; congruence.
Qed.

Lemma lookup_write : forall l k j v,
  lookup j (write l k v) =
  if Nat.eqb j k then option_map (fun o => finish o v) (lookup j l)
  else lookup j l.
Proof.
  intros l k j v. unfold write. induction l as [|o xs IH].
  - now destruct (Nat.eqb j k).
  - simpl. destruct (Nat.eqb (key o) k) eqn:E; simpl;
      destruct (Nat.eqb (key o) j) eqn:F; try exact IH;
      apply Nat.eqb_eq in F; subst j; now rewrite E.
Qed.

Theorem R04_isolated : forall a l q v rows,
  submit a l q v = (true, rows) ->
  (exists o, lookup (ref q) l = Some o /\ lookup (ref q) rows = Some (finish o v)) /\
  (forall j, j <> ref q -> lookup j rows = lookup j l).
Proof.
  intros a l q v rows H. unfold submit in H.
  destruct (can_submit a l q) eqn:D; inversion H; subst rows. split.
  - unfold can_submit in D. destruct (lookup (ref q) l) as [o|] eqn:E; [|discriminate].
    exists o. split; [reflexivity|]. now rewrite lookup_write, Nat.eqb_refl, E.
  - intros j Hj. apply Nat.eqb_neq in Hj. now rewrite lookup_write, Hj.
Qed.

Theorem R05_once : forall a l q v rows b next w,
  submit a l q v = (true, rows) -> ref next = ref q ->
  submit b rows next w = (false, rows).
Proof.
  intros a l q v rows b next w H Href.
  destruct (R04_isolated _ _ _ _ _ H) as [[o [_ E]] _].
  unfold submit, can_submit. rewrite Href, E. unfold allowed. simpl.
  now rewrite andb_false_r.
Qed.

Lemma other_allowed : forall a l q k v, ref q <> k ->
  can_submit a (write l k v) q = can_submit a l q.
Proof.
  intros a l q k v H. apply Nat.eqb_neq in H. unfold can_submit.
  now rewrite lookup_write, H.
Qed.

Lemma write_commutes : forall l i j x y, i <> j ->
  write (write l i x) j y = write (write l j y) i x.
Proof.
  intros l i j x y H. unfold write. rewrite !map_map.
  apply map_ext. intros o. destruct (Nat.eqb (key o) i) eqn:I;
    destruct (Nat.eqb (key o) j) eqn:J; simpl; rewrite ?I, ?J; try reflexivity.
  apply Nat.eqb_eq in I. apply Nat.eqb_eq in J. congruence.
Qed.

Theorem R06_commutes : forall a l q r x y,
  ref q <> ref r -> can_submit a l q = true -> can_submit a l r = true ->
  submit a (snd (submit a l q x)) r y = submit a (snd (submit a l r y)) q x /\
  fst (submit a (snd (submit a l q x)) r y) = true.
Proof.
  intros a l q r x y H Hq Hr. unfold submit. rewrite Hq, Hr. simpl.
  rewrite other_allowed, other_allowed by congruence.
  rewrite Hr, Hq, write_commutes by assumption. auto.
Qed.

Theorem R07_regrant : forall a l o q v, state a = Active ->
  lookup (ref q) l = Some o -> stamp o = epoch a ->
  submit (grant (revoke a) (action a) (target a)) l q v = (false, l).
Proof.
  intros [t s e act dst] l o q v Ha E Hv. simpl in *. subst s.
  unfold submit, can_submit. rewrite E. unfold allowed. simpl. rewrite Hv.
  destruct (Nat.eqb e (version q)) eqn:C.
  - apply Nat.eqb_eq in C. rewrite <- C.
    rewrite (proj2 (Nat.eqb_neq e (S e)) (Nat.neq_succ_diag_r e)).
    now repeat rewrite andb_false_r, ?andb_false_l.
  - now repeat rewrite andb_false_r, ?andb_false_l.
Qed.

Lemma keys_unchanged : forall l k v, map key (write l k v) = map key l.
Proof.
  intros l k v. unfold write. rewrite map_map. apply map_ext.
  intros o. now destruct (Nat.eqb (key o) k).
Qed.

Lemma issue_unique : forall a l k who, unique l -> unique (snd (issue a l k who)).
Proof.
  intros a l k who H. unfold issue.
  destruct (_ && _) eqn:E; [|exact H].
  apply andb_true_iff in E as [_ E]. apply negb_true_iff in E.
  unfold unique. simpl. constructor; [|exact H].
  intros Hin. assert (existsb (Nat.eqb k) (map key l) = true) as F.
  { apply existsb_exists. exists k. split; [assumption|apply Nat.eqb_refl]. }
  congruence.
Qed.

Theorem R08_unique : forall a l c, unique l -> unique (snd (step a l c)).
Proof.
  intros a l c H. destruct c as [act dst| | |k who|q|q v]; simpl; try exact H.
  - destruct (state a); exact H.
  - pose proof (issue_unique a l k who H) as Hu. destruct (issue a l k who); exact Hu.
  - unfold submit. destruct (can_submit a l q); simpl; [|exact H].
    unfold unique. now rewrite keys_unchanged.
Qed.

Corollary accepted_iff : forall a l q v, unique l ->
  (fst (submit a l q v) = true <-> valid_submission a l q).
Proof.
  intros a l q v U. rewrite <- (submit_correct a l q U).
  unfold submit. now destruct (can_submit a l q).
Qed.

(* The invariant applies to every finite run starting from the empty table. *)
Definition advance (s : authority * ledger) (c : command) :=
  let '(_, a, l) := step (fst s) (snd s) c in (a, l).

Corollary unique_history : forall a events,
  unique (snd (fold_left advance events (a, []))).
Proof.
  intros a events.
  assert (H : forall s, unique (snd s) ->
    unique (snd (fold_left advance events s))).
  { induction events as [|c rest IH]; intros [auth l] U.
    - exact U.
    - simpl. apply IH. unfold advance. simpl.
      pose proof (R08_unique auth l c U) as K.
      destruct (step auth l c) as [[ok next] rows]. exact K. }
  apply H. constructor.
Qed.

Lemma pending_iff : forall a who o,
  pending a who o = true <->
  owner o = who /\ stamp o = epoch a /\ result o = None.
Proof.
  intros a who o. unfold pending. rewrite !andb_true_iff, !Nat.eqb_eq.
  destruct (result o); intuition congruence.
Qed.

Theorem R09_issue_iff : forall a l k who,
  fst (issue a l k who) = true <-> valid_issue a l k who.
Proof.
  intros a l k who. unfold issue, valid_issue.
  assert (H : forall b : bool,
    fst (if b then (true, Order k who (epoch a) (action a) (target a) None :: l)
         else (false, l)) = b) by now destruct b.
  rewrite H, !andb_true_iff, !negb_true_iff, <- !not_true_iff_false.
  rewrite !existsb_exists.
  setoid_rewrite pending_iff.
  setoid_rewrite Nat.eqb_eq.
  assert (K : (exists x, In x (map key l) /\ k = x) <-> In k (map key l)).
  { split; [intros [x [Hin ->]]; exact Hin | intros Hin; now exists k]. }
  rewrite K. unfold active. destruct (state a); intuition congruence.
Qed.

Theorem R10_reissue : forall a l k who act dst,
  state a <> Closed -> (forall o, In o l -> stamp o <= epoch a) ->
  ~In k (map key l) ->
  fst (issue (grant a act dst) l k who) = true.
Proof.
  intros a l k who act dst Hopen Hbound Hkey.
  apply R09_issue_iff. unfold valid_issue, grant.
  destruct (state a); try contradiction; simpl; split; try reflexivity.
  all: split; [|exact Hkey]; intros [o [Hin [_ [He _]]]];
    specialize (Hbound o Hin); rewrite He in Hbound;
    exact (Nat.nle_succ_diag_l _ Hbound).
Qed.

Print Assumptions allowed_iff.
Print Assumptions lookup_member.
Print Assumptions lookup_unique.
Print Assumptions R01_sound.
Print Assumptions R02_complete.
Print Assumptions submit_correct.
Print Assumptions R03_rejected.
Print Assumptions lookup_write.
Print Assumptions R04_isolated.
Print Assumptions R05_once.
Print Assumptions other_allowed.
Print Assumptions write_commutes.
Print Assumptions R06_commutes.
Print Assumptions R07_regrant.
Print Assumptions keys_unchanged.
Print Assumptions issue_unique.
Print Assumptions R08_unique.
Print Assumptions accepted_iff.
Print Assumptions unique_history.
Print Assumptions pending_iff.
Print Assumptions R09_issue_iff.
Print Assumptions R10_reissue.

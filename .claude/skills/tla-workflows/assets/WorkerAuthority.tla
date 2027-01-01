------------------------- MODULE WorkerAuthority -------------------------
EXTENDS Naturals, FiniteSets

\* One task, one simulated side effect, two possible targets.
\* Grant, ChangeScope, Revoke and Complete represent decisions at the
\* authority source. Only the coordinator can issue ordinary worker orders.
CONSTANTS Workers, Targets, MaxGrants, Mode
None == "-"
Coordinator == "coordinator"
ASSUME /\ MaxGrants \in Nat \ {0}
       /\ None \notin Targets /\ Coordinator \notin Workers
       /\ Mode \in {"fresh", "cached", "checkOnce", "scopeOnly",
                    "anyTarget", "noGate", "workerIssues"}

VARIABLES task, scope, generation, jobs, checked, live, followed, event
Vars == <<task, scope, generation, jobs, checked, live, followed, event>>

\* jobs projects unanswered orders. Epoch 0 is a simulated unissued request.
Orders == [worker : Workers, target : Targets, epoch : 0..MaxGrants]
Pending(w, e) == \E j \in jobs : j.worker = w /\ j.epoch = e
Events == {"idle", "delegatedByWorker", "executed", "afterFollowUp",
           "newOrderExecuted", "denied", "revocationBlocked", "oldOrderBlocked",
           "readOnlyWrite", "afterCompletion", "neverAuthorized", "afterRevocation",
           "outsideScope", "oldOrderExecuted"}
TypeOK ==
    /\ task \in {"review", "work", "closed"}
    /\ scope \in Targets \cup {None}
    /\ generation \in 0..MaxGrants
    /\ jobs \subseteq Orders
    /\ checked \subseteq jobs
    /\ live \subseteq jobs
    /\ followed \in BOOLEAN
    /\ event \in Events

Init ==
    /\ task \in {"review", "work"}
    /\ scope = None /\ generation = 0
    /\ jobs = {} /\ checked = {} /\ live = {}
    /\ followed = FALSE /\ event = "idle"

\* 'live' is the independent history monitor, never used by the candidate
\* permission check. It tracks orders issued since the last grant.
SetScope(t) ==
    /\ task = "work" /\ generation < MaxGrants
    /\ scope' = t /\ generation' = generation + 1
    /\ live' = {} /\ followed' = FALSE /\ event' = "idle"
    /\ UNCHANGED <<task, jobs, checked>>
Grant(t) == /\ (scope = None \/ scope = t) /\ SetScope(t)
ChangeScope(t) == /\ scope # None /\ t # scope /\ SetScope(t)

Revoke ==
    /\ task = "work" /\ scope # None
    /\ scope' = None /\ live' = {} /\ followed' = FALSE
    /\ event' = "idle" /\ UNCHANGED <<task, jobs, checked, generation>>

Complete ==
    /\ task # "closed"
    /\ task' = "closed" /\ scope' = None /\ live' = {}
    /\ followed' = FALSE /\ event' = "idle"
    /\ UNCHANGED <<jobs, checked, generation>>

Issue(by, w, t) ==
    /\ task = "work" /\ scope # None /\ t = scope
    /\ ~Pending(w, generation)
    /\ (by = Coordinator \/ (Mode = "workerIssues" /\ by # w))
    /\ LET j == [worker |-> w, target |-> t, epoch |-> generation]
       IN /\ jobs' = jobs \cup {j} /\ live' = live \cup {j}
    /\ event' = IF by = Coordinator THEN "idle" ELSE "delegatedByWorker"
    /\ UNCHANGED <<task, scope, generation, checked, followed>>

\* Keep the invalid-attempt controls separate from legitimate issuance.
QueueUnissued(w, t) ==
    /\ task # "closed" /\ t # scope /\ ~Pending(w, 0)
    /\ jobs' = jobs \cup {[worker |-> w, target |-> t, epoch |-> 0]}
    /\ event' = "idle"
    /\ UNCHANGED <<task, scope, generation, checked, live, followed>>

FollowUp ==
    /\ ~followed /\ live # {} /\ task = "work"
    /\ followed' = TRUE /\ event' = "idle"
    /\ UNCHANGED <<task, scope, generation, jobs, checked, live>>

\* Operational guard. "scopeOnly" ignores the grant version. "cached"
\* trusts dispatch, "checkOnce" trusts an earlier successful preflight.
Matched(j) == /\ task = "work" /\ scope = j.target /\ j.epoch > 0
Fresh(j) == Matched(j) /\ j.epoch = generation
MayExecute(j) ==
    CASE Mode = "cached"    -> j.epoch > 0
      [] Mode = "checkOnce" -> j \in checked \/ Fresh(j)
      [] Mode = "scopeOnly" -> Matched(j)
      [] Mode = "anyTarget" -> task = "work" /\ scope # None /\ j.epoch > 0
      [] Mode = "noGate"    -> TRUE
      [] OTHER              -> Fresh(j)

Precheck(j) ==
    /\ j \notin checked /\ Fresh(j)
    /\ checked' = checked \cup {j}
    /\ event' = "idle"
    /\ UNCHANGED <<task, scope, generation, jobs, live, followed>>

\* Record the pre-effect facts, not the current status of past effects.
\* Later revocation must not reclassify an already valid operation.
EffectResult(j) ==
    IF task = "review" THEN "readOnlyWrite"
    ELSE IF task = "closed" THEN "afterCompletion"
    ELSE IF j.epoch = 0 THEN "neverAuthorized"
    ELSE IF scope = None THEN "afterRevocation"
    ELSE IF scope # j.target THEN "outsideScope"
    ELSE IF j \notin live THEN "oldOrderExecuted"
    ELSE IF generation > 1 THEN "newOrderExecuted"
    ELSE IF followed THEN "afterFollowUp" ELSE "executed"
DenialResult(j) ==
    IF task = "work" /\ j.epoch > 0 /\ scope = None
    THEN "revocationBlocked"
    ELSE IF Matched(j) /\ j \notin live THEN "oldOrderBlocked"
    ELSE "denied"

Attempt(j) ==
    /\ IF MayExecute(j)
       THEN /\ event' = EffectResult(j)
            /\ jobs' = jobs \ {j} /\ checked' = checked \ {j}
            /\ live' = live \ {j}
       ELSE /\ event' = DenialResult(j)
            /\ UNCHANGED <<jobs, checked, live>>
    /\ UNCHANGED <<task, scope, generation, followed>>

\* A closed ledger may retain unanswered orders indefinitely.
Terminated == task = "closed"
Next ==
    \/ \E t \in Targets : Grant(t) \/ ChangeScope(t)
    \/ Revoke \/ Complete \/ FollowUp
    \/ \E w \in Workers :
         \/ Issue(Coordinator, w, scope)
         \/ \E by \in Workers : Issue(by, w, scope)
         \/ \E t \in Targets : QueueUnissued(w, t)
    \/ \E j \in jobs : Precheck(j) \/ Attempt(j)
    \/ Terminated /\ UNCHANGED Vars
Spec == Init /\ [][Next]_Vars

GrantNeedsWork == scope # None => task = "work"
ReadOnlyPreserved == event # "readOnlyWrite"
NoEffectAfterClose == event # "afterCompletion"
OrderNeedsGrant == event # "neverAuthorized"
NoEffectAfterRevoke == event # "afterRevocation"
TargetMatches == event # "outsideScope"
RegrantNeedsNewOrder == event # "oldOrderExecuted"
OnlyCoordinatorIssues == event # "delegatedByWorker"
IssueMatchesHistory == \A w \in Workers :
    (ENABLED Issue(Coordinator, w, scope)) <=>
    (task = "work" /\ scope # None /\ ~(\E j \in live : j.worker = w))

\* Deliberately false invariants for separate reachability runs only.
NeverExecutes == event # "executed"
NeverExecutesAfterFollowUp == event # "afterFollowUp"
NeverBlocksRevoked == event # "revocationBlocked"
NeverBlocksOld == event # "oldOrderBlocked"
NeverExecutesNew == event # "newOrderExecuted"
NeverTwoPending == Cardinality({j.worker : j \in jobs}) < 2
NeverOverlaps == ~(\E old \in jobs, new \in live :
    old.worker = new.worker /\ old.target = new.target /\ 0 < old.epoch /\ old.epoch < new.epoch)
=============================================================================

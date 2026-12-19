------------------------- MODULE TicketAcceptance -------------------------
EXTENDS Naturals

\* Only the two implementation epochs. The review order cannot deliver code.
CONSTANT Gate, Passing
VARIABLES revision, receipt, evidence, resolved
vars == <<revision, receipt, evidence, resolved>>

Init == /\ revision = 2 /\ receipt = 0 /\ evidence = 0 /\ resolved = FALSE

\* A late result may arrive, but the normal receiver requires the current order.
Receive(k) ==
    /\ k \in 2..revision
    /\ (k = revision \/ Gate = "oldOrder")
    /\ receipt' = k
    /\ UNCHANGED <<revision, evidence, resolved>>

\* A new code revision invalidates the earlier receipt. A late proof may still arrive.
Revise ==
    /\ revision = 2 /\ receipt = 2
    /\ revision' = 3 /\ receipt' = 0
    /\ UNCHANGED <<evidence, resolved>>

Report(k) ==
    /\ k \in 2..revision
    /\ evidence' = k
    /\ UNCHANGED <<revision, receipt, resolved>>

\* All other ticket requirements are held satisfied here. Both builds completed.
Resolve ==
    /\ receipt # 0
    /\ (Gate = "buildOnly" \/ (evidence \in Passing /\ (Gate = "oldProof" \/ evidence = revision)))
    /\ resolved' = TRUE
    /\ UNCHANGED <<revision, receipt, evidence>>

Next == IF resolved THEN UNCHANGED vars
        ELSE Revise \/ Resolve \/ (\E k \in 2..revision : Receive(k) \/ Report(k))
Spec == Init /\ [][Next]_vars
Bound == revision \in 2..3 /\ receipt \in 0..revision /\ evidence \in 0..revision
SameRevision == resolved => (receipt = revision /\ evidence = revision /\ revision \in Passing)
NeverResolveFinal == ~(resolved /\ revision = 3)
=============================================================================

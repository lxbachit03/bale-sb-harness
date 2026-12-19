--------------------------- MODULE EpochRegrant ---------------------------
EXTENDS WorkerAuthority

\* Shared projection of rocq-pilot/replay.py's two regrant histories.
\* The receiver also gets a relabeled request and a completed UUID replay.
\* Neither has a corresponding WorkerAuthority action.
VARIABLES pc, withRevoke
ReplayVars == <<Vars, pc, withRevoke>>
W == CHOOSE w \in Workers : TRUE
T == CHOOSE t \in Targets : TRUE
A == [worker |-> W, target |-> T, epoch |-> 1]
B == [worker |-> W, target |-> T, epoch |-> 2]
Dispatch == Issue(Coordinator, W, T)

Start == Init /\ task = "work" /\ pc = 0 /\ withRevoke \in BOOLEAN
Move ==
    /\ UNCHANGED withRevoke
    /\ \/ /\ pc = 0 /\ Grant(T) /\ pc' = 1
       \/ /\ pc = 1 /\ Dispatch /\ pc' = 2
       \/ /\ pc = 2 /\ withRevoke /\ Revoke /\ pc' = 3
       \/ /\ (pc = 3 \/ (pc = 2 /\ ~withRevoke)) /\ Grant(T) /\ pc' = 4
       \/ /\ pc = 4 /\ Dispatch /\ pc' = 5
       \/ /\ pc = 5 /\ ~(ENABLED Dispatch) /\ UNCHANGED Vars /\ pc' = 6
       \/ /\ pc = 6 /\ A \in jobs /\ Attempt(A) /\ pc' = 7
       \/ /\ pc = 7 /\ B \in jobs /\ Attempt(B) /\ pc' = 8
       \/ /\ pc = 8 /\ Dispatch /\ pc' = 9
       \/ /\ pc = 9 /\ UNCHANGED ReplayVars

Replay == Start /\ [][Move]_ReplayVars

\* A disabled required action deadlocks before pc 9. Compare the pending
\* projection again after the last issue, which uses a different UUID.
MatchesLedger ==
    /\ (pc \in {2, 3, 4} => jobs = {A})
    /\ (pc \in {5, 6, 7, 9} => jobs = {A, B} /\ live = {B})
    /\ (pc = 7 => event = "oldOrderBlocked")
    /\ (pc = 8 => event = "newOrderExecuted" /\ jobs = {A} /\ live = {})
=============================================================================

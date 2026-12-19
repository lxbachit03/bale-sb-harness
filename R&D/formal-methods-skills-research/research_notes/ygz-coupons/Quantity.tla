------------------------------ MODULE Quantity ------------------------------
EXTENDS Naturals, Sequences, Observations
CONSTANT Mode
VARIABLES initial, left, phase, seen, successes, path, ledger
vars == <<initial, left, phase, seen, successes, path, ledger>>
Clients == 1..2

Init ==
    /\ initial \in 0..3
    /\ left = initial
    /\ phase = [i \in Clients |-> 0]
    /\ seen = [i \in Clients |-> 0]
    /\ successes = 0 /\ path = <<>> /\ ledger = <<>>

Read(i) ==
    /\ phase[i] = 0
    /\ phase' = [phase EXCEPT ![i] = 1]
    /\ seen' = [seen EXCEPT ![i] = left]
    /\ path' = Append(path, i)
    /\ UNCHANGED <<initial, left, successes, ledger>>

Finish(i) ==
    LET offer == seen[i] > 0
        ok == offer /\ (Mode # "atomic" \/ left > 0)
        next == IF ~ok THEN left
                ELSE CASE Mode = "original" -> seen[i]
                       [] Mode = "snapshot" -> seen[i] - 1
                       [] Mode = "atomic"   -> left - 1
    IN  /\ phase[i] = 1
        /\ phase' = [phase EXCEPT ![i] = 2]
        /\ path' = Append(path, i+2)
        /\ successes' = IF ok THEN successes+1 ELSE successes
        /\ left' = next
        /\ ledger' = Append(ledger, <<i, seen[i], offer, left, next, ok>>)
        /\ UNCHANGED <<initial, seen>>

Done == \A i \in Clients : phase[i] = 2
Next == (\E i \in Clients : Read(i) \/ Finish(i)) \/ (Done /\ UNCHANGED vars)
Spec == Init /\ [][Next]_vars
Bounded == left \in 0..initial /\ successes \in 0..2
Conserved == left + successes = initial
Capacity == successes <= initial
ProgressAtEnd == Done => successes = (IF initial >= 2 THEN 2 ELSE initial)
MatchesCSharp == Done => <<initial, path, ledger>> \in Observed
=============================================================================

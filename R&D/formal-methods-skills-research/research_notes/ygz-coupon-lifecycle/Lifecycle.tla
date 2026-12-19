---------------------------- MODULE Lifecycle -----------------------------
EXTENDS Naturals, FiniteSets
CONSTANTS Mode, Initial
Keys == {1,2}
VARIABLES available, held, stored, confirmed, released, expired, late, lost
vars == <<available, held, stored, confirmed, released, expired, late, lost>>

Init == /\ available = Initial /\ held = {} /\ stored = {} /\ confirmed = {}
        /\ released = {} /\ expired = FALSE /\ late = {} /\ lost = {}
New(k) == k \notin (held \cup stored \cup confirmed \cup released)

Claim(k) ==
    /\ New(k) /\ available > 0 /\ (~expired \/ Mode = "ignoreExpiry")
    /\ held' = held \cup {k}
    /\ available' = IF Mode = "noDebit" THEN available ELSE available - 1
    /\ late' = IF expired THEN late \cup {k} ELSE late
    /\ UNCHANGED <<stored, confirmed, released, expired, lost>>

Commit(k) ==
    /\ k \in held \ stored
    /\ stored' = stored \cup {k}
    /\ UNCHANGED <<available, held, confirmed, released, expired, late, lost>>

LoseReply(k) ==
    /\ k \in held /\ k \notin lost
    /\ lost' = lost \cup {k}
    /\ UNCHANGED <<available, held, stored, confirmed, released, expired, late>>

Finish(k) ==
    /\ k \in (held \cap stored)
    /\ held' = held \ {k} /\ confirmed' = confirmed \cup {k}
    /\ UNCHANGED <<available, stored, released, expired, late, lost>>

Reject(k) ==
    /\ k \in held
    /\ (k \notin stored \/ (Mode = "blindRefund" /\ k \in lost))
    /\ released' = released \cup {k} /\ held' = held \ {k}
    /\ available' = IF Mode = "noRefund" THEN available ELSE available + 1
    /\ UNCHANGED <<stored, confirmed, expired, late, lost>>

Retry(k) ==
    /\ k \in lost /\ k \in held /\ Mode = "repeatDebit" /\ available > 0
    /\ available' = available - 1
    /\ UNCHANGED <<held, stored, confirmed, released, expired, late, lost>>

Expire == /\ ~expired /\ expired' = TRUE
          /\ UNCHANGED <<available, held, stored, confirmed, released, late, lost>>

Next == Expire \/ (\E k \in Keys : Claim(k) \/ Commit(k) \/ Finish(k)
                         \/ Reject(k) \/ LoseReply(k) \/ Retry(k))
        \/ (expired /\ held = {} /\ UNCHANGED vars)
Spec == Init /\ [][Next]_vars
TypeOK == /\ available \in 0..(Initial+2) /\ expired \in BOOLEAN
          /\ {held,stored,confirmed,released,late,lost} \subseteq SUBSET Keys
Balanced == available + Cardinality(held) + Cardinality(confirmed) = Initial
Linked == /\ stored \subseteq (held \cup confirmed) /\ confirmed \subseteq stored
          /\ released \cap stored = {}
Fresh == late = {}
NeverRecovered == confirmed \cap lost = {}
=============================================================================

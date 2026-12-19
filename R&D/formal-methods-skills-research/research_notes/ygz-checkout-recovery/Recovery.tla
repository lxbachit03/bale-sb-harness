-------------------------- MODULE Recovery --------------------------
EXTENDS Naturals

\* One checkout has durably parked its lines and reserved the last use.
\* A crash may have happened just before or after committing the order.
CONSTANT Mode
VARIABLES result, visible, claim, checkout, restored, free
vars == <<result, visible, claim, checkout, restored, free>>

Init == /\ result \in {"missing", "stored", "rejected"}
        /\ visible = FALSE /\ claim = "held"
        /\ checkout = (IF Mode = "early" THEN "Confirmed" ELSE "Pending")
        /\ restored = 0 /\ free = 0

Reconnect == /\ ~visible /\ visible' = TRUE
             /\ UNCHANGED <<result, claim, checkout, restored, free>>

\* Resume a known retryable order. This action assumes a durable payload.
Resume == /\ visible /\ claim = "held" /\ result = "missing"
          /\ result' \in {"stored", "rejected"}
          /\ UNCHANGED <<visible, claim, checkout, restored, free>>

Scan == /\ Mode # "noScan" /\ claim = "held"
        /\ ((visible /\ result # "missing") \/ Mode = "blindRefund")
        /\ claim' = (IF visible /\ result = "stored" THEN "confirmed" ELSE "released")
        /\ free' = (IF claim' = "confirmed" THEN 0 ELSE 1)
        /\ UNCHANGED <<result, visible, checkout, restored>>

Settle == /\ claim # "held"
          /\ (checkout = "Pending" \/ (Mode = "duplicate" /\ restored = 1))
          /\ checkout' = (IF claim = "confirmed" THEN "Confirmed" ELSE "Failed")
          /\ restored' = (IF claim = "released" THEN restored + 1 ELSE restored)
          /\ UNCHANGED <<result, visible, claim, free>>

Next == Reconnect \/ Resume \/ Scan \/ Settle \/ UNCHANGED vars
Spec == Init /\ [][Next]_vars
        /\ WF_vars(Reconnect) /\ WF_vars(Resume) /\ WF_vars(Scan) /\ WF_vars(Settle)
Safe == /\ (~visible => claim = "held")
        /\ (claim = "confirmed" => (result = "stored" /\ free = 0))
        /\ (claim = "released" => (result = "rejected" /\ free = 1))
        /\ (checkout = "Confirmed" => claim = "confirmed")
        /\ (checkout = "Failed" => claim = "released")
        /\ restored = (IF checkout = "Failed" THEN 1 ELSE 0)
Terminates == <>(checkout # "Pending")
=====================================================================

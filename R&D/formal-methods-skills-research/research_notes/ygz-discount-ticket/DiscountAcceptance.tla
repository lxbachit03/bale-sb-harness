------------------------ MODULE DiscountAcceptance ------------------------
EXTENDS Naturals

\* Epoch 2 delivered a wire change. Epoch 3 only changed pricing.
\* Both have the same wire inputs, but different cart inputs.
CONSTANT Gate, WirePass, CartPass
VARIABLES revision, receipt, wire, cart, resolved
vars == <<revision, receipt, wire, cart, resolved>>

Init == /\ revision = 2 /\ receipt = 0 /\ wire = 0 /\ cart = 0
        /\ resolved = FALSE

Receive(k) == /\ k \in 2..revision
              /\ (k = revision \/ Gate = "oldOrder")
              /\ receipt' = k
              /\ UNCHANGED <<revision, wire, cart, resolved>>

Report(k) == /\ k \in 2..revision
             /\ (\/ /\ wire' = k /\ UNCHANGED cart
                 \/ /\ cart' = k /\ UNCHANGED wire)
             /\ UNCHANGED <<revision, receipt, resolved>>

PriceChange == /\ revision = 2 /\ receipt = 2
               /\ revision' = 3 /\ receipt' = 0
               /\ UNCHANGED <<wire, cart, resolved>>

Resolve == /\ receipt # 0
           /\ wire \in WirePass
           /\ (\/ Gate = "wireOnly"
               \/ (cart = revision /\ (cart \in CartPass \/ Gate = "ignoreVerdict"))
               \/ (Gate = "oldReport" /\ cart # 0 /\ revision \in CartPass))
           /\ resolved' = TRUE
           /\ UNCHANGED <<revision, receipt, wire, cart>>

Next == IF resolved THEN UNCHANGED vars
        ELSE PriceChange \/ Resolve \/ (\E k \in 2..revision : Receive(k) \/ Report(k))
Spec == Init /\ [][Next]_vars
Bound == /\ revision \in 2..3 /\ receipt \in 0..revision
         /\ wire \in 0..revision /\ cart \in 0..revision /\ resolved \in BOOLEAN
Valid == resolved => (receipt = revision /\ wire \in WirePass /\ revision \in WirePass
                      /\ cart = revision /\ cart \in CartPass)
NoReuse == ~(resolved /\ revision = 3 /\ wire = 2 /\ cart = 3)
=============================================================================

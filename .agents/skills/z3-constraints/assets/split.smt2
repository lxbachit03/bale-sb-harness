; Illustrative policy. Two equal lines, each worth 1..100 cents.
; An odd remainder belongs to the first line.
(set-logic QF_LIA)
(set-option :produce-models true)
(declare-const price Int)
(declare-const discount Int)
(assert (and (<= 1 price) (<= price 100)))
(assert (and (<= 0 discount) (<= discount (* 2 price))))
(define-fun second () Int (div discount 2))
(define-fun first () Int (- discount second))

; Establish an odd, feasible split.
(push 1)
(assert (= discount 1))
(check-sat)
(get-value (price discount first second))
(pop 1)

; Control. Rounding both halves up can spend too much.
(push 1)
(define-fun up () Int (div (+ discount 1) 2))
(assert (> (* 2 up) discount))
(check-sat)
(get-value (price discount up))
(pop 1)

; Look for any breach of conservation, capacity or tie order.
(assert (not (and (= (+ first second) discount)
                  (<= 0 second) (<= second first) (<= first price)
                  (<= (- first second) 1))))
(check-sat)
(exit)

; YGZ ticket.md, CalculateEfficientCart and AllocateCoupon.
; Three lines, quantities 1. Every ordered partition of 12 cents (including
; zero lines), every legal raw percentage at 12 places, every monetary cap.
; Zero cap has the same arithmetic effect as null. All quantities here are
; integers. Values in this domain fit the C# long and Int128 intermediates.
(set-logic QF_LIA)
(set-option :produce-models true)
(declare-const a Int)
(declare-const b Int)
(declare-const c Int)
(declare-const cap Int)
(declare-const p Int)
(assert (and (<= 0 a) (<= 0 b) (<= 0 c) (= (+ a b c) 12)))
(assert (and (<= 0 cap) (<= cap 999999999999999999)))
(assert (and (<= 0 p) (<= p 100000000000000)))

; p is the supplied decimal times 10^12. points is normalized in that scale.
(define-fun points () Int (ite (and (> p 0) (<= p 1000000000000)) (* 100 p) p))
(define-fun limit () Int (ite (and (> cap 0) (< cap 12)) cap 12))
(define-fun raw () Int (* 12 points))
(define-fun upper () Int (* 100000000000000 limit))
(define-fun clipped () Int (ite (< raw upper) raw upper))
(define-fun discount () Int (div (+ clipped 50000000000000) 100000000000000))

; Explicit cases implement discount*n without symbolic multiplication.
; discount outside 0..12 is itself a violation in the final query.
(define-fun product ((n Int)) Int
    (ite (= discount 0) (* 0 n)
    (ite (= discount 1) (* 1 n)
    (ite (= discount 2) (* 2 n)
    (ite (= discount 3) (* 3 n)
    (ite (= discount 4) (* 4 n)
    (ite (= discount 5) (* 5 n)
    (ite (= discount 6) (* 6 n)
    (ite (= discount 7) (* 7 n)
    (ite (= discount 8) (* 8 n)
    (ite (= discount 9) (* 9 n)
    (ite (= discount 10) (* 10 n)
    (ite (= discount 11) (* 11 n)
      (* 12 n))))))))))))))
(define-fun whole ((n Int)) Int (div (product n) 12))
(define-fun frac ((n Int)) Int (mod (product n) 12))
(define-fun left () Int (- discount (+ (whole a) (whole b) (whole c))))

; Stable descending order: count lines ahead, including equal earlier lines.
(define-fun rank0 () Int (+ (ite (> (frac b) (frac a)) 1 0)
                            (ite (> (frac c) (frac a)) 1 0)))
(define-fun rank1 () Int (+ (ite (>= (frac a) (frac b)) 1 0)
                            (ite (> (frac c) (frac b)) 1 0)))
(define-fun rank2 () Int (+ (ite (>= (frac a) (frac c)) 1 0)
                            (ite (>= (frac b) (frac c)) 1 0)))
(define-fun allocate ((n Int) (rank Int)) Int (+ (whole n) (ite (< rank left) 1 0)))
(define-fun x () Int (allocate a rank0))
(define-fun y () Int (allocate b rank1))
(define-fun z () Int (allocate c rank2))

; Independent requirements. Reference discount uses exact fractions for
; the two p conventions and the midpoint interval, without integer rounding.
(define-fun target () Int (ite (<= p 1000000000000) (* 1200 p) (* 12 p)))
(define-fun capValue () Int (* 100000000000000 cap))
(define-fun cappedTarget () Int
  (ite (and (> cap 0) (> target capValue)) capValue target))
(define-fun delta () Int (- cappedTarget (* 100000000000000 discount)))
(define-fun validCart () Bool
  (and (<= 0 discount) (<= discount 12)
       (<= (- 50000000000000) delta) (< delta 50000000000000)))

; Residual = 12 * (ideal share - assigned cents).
; Each share must be floor or ceiling, with exact shares unchanged.
; A higher remainder may not lose to a smaller one. With equal remainders
; the earlier index must win. Thus earlier residual minus later residual
; is strictly below 12, whereas the reverse may equal 12.
(define-fun residual ((n Int) (q Int)) Int (- (product n) (* 12 q)))
(define-fun validLine ((n Int) (q Int)) Bool
  (and (<= 0 q) (<= q n) (< (- 12) (residual n q)) (< (residual n q) 12)))
(define-fun priority ((i Int) (j Int)) Bool (and (< (- i j) 12) (<= (- j i) 12)))
(define-fun validSplit ((u Int) (v Int) (w Int)) Bool
  (and (= (+ u v w) discount)
       (= (+ (- a u) (- b v) (- c w)) (- 12 discount))
       (validLine a u) (validLine b v) (validLine c w)
       (priority (residual a u) (residual b v))
       (priority (residual a u) (residual c w))
       (priority (residual b v) (residual c w))))

; Reachable domain. Require a binding cap and two leftover cents.
(push 1)
(assert (and (> cap 0) (< cap 12) (> raw upper) (= left 2)))
(check-sat)
(get-value (a b c p cap points discount left x y z))
(pop 1)

; Faulty control 1. Round each line to nearest, half up.
(define-fun naive ((n Int)) Int (div (+ (product n) 6) 12))
(push 1)
(assert (and (= p 500000000000) (= cap 0) (< 0 a) (< a b) (< b c)))
(assert (not (= (+ (naive a) (naive b) (naive c)) discount)))
(check-sat)
(get-value (a b c p cap discount (naive a) (naive b) (naive c) left x y z))
(pop 1)

; Faulty control 2. Reverse tie preference without changing the total.
(define-fun late0 () Int (allocate a (+ (ite (>= (frac b) (frac a)) 1 0)
                                      (ite (>= (frac c) (frac a)) 1 0))))
(define-fun late1 () Int (allocate b (+ (ite (> (frac a) (frac b)) 1 0)
                                      (ite (>= (frac c) (frac b)) 1 0))))
(define-fun late2 () Int (allocate c (+ (ite (> (frac a) (frac c)) 1 0)
                                      (ite (> (frac b) (frac c)) 1 0))))
(push 1)
(assert (and (= a b) (= b c) (= left 2) (= cap 0)))
(assert (and (= (+ late0 late1 late2) discount) (not (validSplit late0 late1 late2))))
(check-sat)
(get-value (a b c p cap discount left late0 late1 late2 x y z))
(pop 1)

; Real violation search, no assumptions retained from witness queries.
(assert (or (not validCart) (< left 0) (> left 2) (not (validSplit x y z))))
(check-sat)
(exit)

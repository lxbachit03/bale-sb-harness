(set-logic QF_LIA)
(set-option :produce-models true)
(get-info :name)
(get-info :version)

; All amounts are integer cents. The largest amount is decimal(18,2).
(define-fun maximum () Int 999999999999999999)
(declare-const subtotal Int)
(assert (<= 0 subtotal maximum))

; CalculateEfficientCart. Cover every scaled numerator in range, including
; values that cannot result from a given percentage and subtotal.
(push 1)
(declare-const numerator Int)
(declare-const cap Int)
(assert (<= 0 numerator (* 100000000000000 maximum)))
(assert (<= 0 cap maximum))
; A zero cap represents a zero or absent cap.
(define-fun limit () Int (ite (and (> cap 0) (< cap subtotal)) cap subtotal))
(define-fun bounded () Int
  (ite (< numerator (* 100000000000000 limit)) numerator (* 100000000000000 limit)))
(define-fun rounded () Int (div (+ bounded 50000000000000) 100000000000000))

; Independent nearest-cent criterion. At the midpoint choose the larger cent.
; Express both caps directly on the scaled amount before rounding.
(define-fun capped () Int (ite (and (> cap 0) (< (* 100000000000000 cap) numerator))
                               (* 100000000000000 cap) numerator))
(define-fun expected () Int (ite (< (* 100000000000000 subtotal) capped)
                                 (* 100000000000000 subtotal) capped))
(define-fun error () Int (- expected (* 100000000000000 rounded)))
(push 1)
; Reachable half-cent at the largest subtotal, 50 percentage points.
(assert (= subtotal maximum))
(assert (= numerator (* 50000000000000 subtotal)))
(assert (= cap 0))
(check-sat)
(get-value (subtotal numerator cap rounded error))
(pop 1)
(assert (or (< rounded 0) (> rounded subtotal) (and (> cap 0) (> rounded cap))
            (< error (- 50000000000000)) (>= error 50000000000000)))
(check-sat)
(pop 1)

; AllocateCoupon. Three ordered lines can be zero or equal.
; Every input here is reachable with quantity 1 and a fixed coupon d.
(declare-const a Int)
(declare-const b Int)
(declare-const c Int)
(declare-const d Int)
(assert (and (>= a 0) (>= b 0) (>= c 0) (= subtotal (+ a b c))))
(assert (and (<= 0 d 5) (<= d subtotal)))

; Exact product for factors 0..5. A whole share cannot exceed d
; since each line is at most the subtotal. No variable-by-variable
; multiplication is needed in the solver.
(define-fun times ((factor Int) (x Int)) Int
 (ite (= factor 0) 0
 (ite (= factor 1) x
 (ite (= factor 2) (* 2 x)
 (ite (= factor 3) (* 3 x)
 (ite (= factor 4) (* 4 x) (* 5 x)))))))
; A zero subtotal forces all products to zero. Denominator 1 models
; the implementation skipping division and assigning zero in that case.
(define-fun denom () Int (ite (= subtotal 0) 1 subtotal))
(declare-const qa Int)
(declare-const qb Int)
(declare-const qc Int)
(assert (and (<= 0 qa 5) (<= 0 qb 5) (<= 0 qc 5)))
(define-fun ra () Int (- (times d a) (times qa denom)))
(define-fun rb () Int (- (times d b) (times qb denom)))
(define-fun rc () Int (- (times d c) (times qc denom)))
(assert (and (<= 0 ra) (< ra denom) (<= 0 rb) (< rb denom) (<= 0 rc) (< rc denom)))
(define-fun left () Int (- d (+ qa qb qc)))

; Model stable descending order by counting lines ahead. Earlier lines win ties.
(define-fun one ((p Bool)) Int (ite p 1 0))
(define-fun award ((r Int) (rank Int)) Int (one (and (> r 0) (< rank left))))
(define-fun da () Int (+ qa (award ra (+ (one (> rb ra)) (one (> rc ra))))))
(define-fun db () Int (+ qb (award rb (+ (one (>= ra rb)) (one (> rc rb))))))
(define-fun dc () Int (+ qc (award rc (+ (one (>= ra rc)) (one (>= rb rc))))))

; Independent contract checks. Each line gets its floor and at most
; one extra cent. Among two lines, the higher priority extra comes first.
(define-fun line-ok ((x Int) (q Int) (r Int) (y Int)) Bool
 (and (<= 0 y x) (<= q y (+ q 1)) (=> (= r 0) (= y q))))
(define-fun pair-ok ((ri Int) (rj Int) (ei Int) (ej Int)) Bool
 (and (=> (> ei ej) (>= ri rj)) (=> (< ei ej) (< ri rj))))
(define-fun valid ((x Int) (y Int) (z Int)) Bool
 (and (= (+ x y z) d)
      (= (+ (- a x) (- b y) (- c z)) (- subtotal d))
      (line-ok a qa ra x) (line-ok b qb rb y) (line-ok c qc rc z)
      (pair-ok ra rb (- x qa) (- y qb))
      (pair-ok ra rc (- x qa) (- z qc))
      (pair-ok rb rc (- y qb) (- z qc))))

; Nonvacuity. Look for a real tie at the cutoff and two cents left.
(push 1)
(assert (and (= left 2) (= rb rc) (> ra rb) (< subtotal 100)))
(check-sat)
(get-value (a b c d qa qb qc ra rb rc left da db dc))
(pop 1)

; Faulty control. Independently round the exact share of each line.
(define-fun bad-a () Int (+ qa (one (>= (* 2 ra) denom))))
(define-fun bad-b () Int (+ qb (one (>= (* 2 rb) denom))))
(define-fun bad-c () Int (+ qc (one (>= (* 2 rc) denom))))
(push 1)
(assert (and (> a 0) (> b 0) (> c 0) (< subtotal 100) (>= d 2)))
(assert (not (= (+ bad-a bad-b bad-c) d)))
(check-sat)
(get-value (a b c d qa qb qc ra rb rc left bad-a bad-b bad-c da db dc))
(pop 1)

; Seek any conservation, capacity, quota, leftover count, or tie violation
; in the exact allocation on the entire three-line domain above.
(assert (or (< left 0) (> left 2) (not (valid da db dc))))
(check-sat)
(exit)

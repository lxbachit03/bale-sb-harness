; ticket.md, CalculatePrice.CalculateEfficientCart, draft 4a5e0572.
; Three positional subtotals, each 0..7 cents. d is any cart discount after
; rounding and limiting, reachable via a fixed coupon with no cap.
; Inputs and products use unsigned 8 bits: sum <= 21, d*w <= 147,
; q <= 7, any candidate <= 8. Signed errors use 16 bits.
(set-logic QF_BV)
(set-option :produce-models true)
(define-sort C () (_ BitVec 8))
(define-sort E () (_ BitVec 16))
(declare-const x C)
(declare-const y C)
(declare-const z C)
(declare-const d C)
(define-fun sum3 ((i C) (j C) (k C)) C (bvadd i (bvadd j k)))
(define-fun s () C (sum3 x y z))
(assert (and (bvule x #x07) (bvule y #x07) (bvule z #x07) (bvule d s)))
; If the subtotal is zero, d is zero. The C# code bypasses division.
(define-fun den () C (ite (= s #x00) #x01 s))
(define-fun base ((w C)) C (bvudiv (bvmul d w) den))
(define-fun remn ((w C)) C (bvurem (bvmul d w) den))
(define-fun left () C (bvsub d (sum3 (base x) (base y) (base z))))
(define-fun bit ((b Bool)) C (ite b #x01 #x00))
; Count predecessors in a stable descending sort by exact remainder.
(define-fun r0 () C (remn x))
(define-fun r1 () C (remn y))
(define-fun r2 () C (remn z))
(define-fun award ((w C) (p Bool) (q Bool)) C
  (bvadd (base w) (bit (bvult (bvadd (bit p) (bit q)) left))))
(define-fun a () C (award x (bvugt r1 r0) (bvugt r2 r0)))
(define-fun b () C (award y (bvuge r0 r1) (bvugt r2 r1)))
(define-fun c () C (award z (bvuge r0 r2) (bvuge r1 r2)))

; Independent specification using signed error from exact quota scaled by s.
; Rounding either way changes a share by strictly less than one cent.
; If i gets a bonus and j does not, err_i - err_j = s + rem_j - rem_i.
; Thus the error gap cannot exceed s, and only an earlier line may win a tie.
(define-fun wide ((u C)) E ((_ zero_extend 8) u))
(define-fun unit () E (wide den))
(define-fun err ((w C) (paid C)) E
  (bvsub (bvmul (wide s) (wide paid)) (bvmul (wide d) (wide w))))
(define-fun quota ((w C) (paid C)) Bool
  (and (bvule paid w)
       (bvslt (bvneg unit) (err w paid)) (bvslt (err w paid) unit)))
(define-fun ordered ((early E) (late E)) Bool
  (and (bvsle (bvsub early late) unit) (bvslt (bvsub late early) unit)))
(define-fun valid ((i C) (j C) (k C)) Bool
  (and (= d (sum3 i j k)) (quota x i) (quota y j) (quota z k)
       (ordered (err x i) (err y j))
       (ordered (err x i) (err z k))
       (ordered (err y j) (err z k))))

; Control 1 independently rounds each line half up and may lose money.
(define-fun separate ((w C)) C
  (bvadd (base w) (bit (bvuge (bvadd (remn w) (remn w)) den))))
; Control 2 reverses ties while still conserving cents.
(define-fun ra () C (award x (bvuge r1 r0) (bvuge r2 r0)))
(define-fun rb () C (award y (bvugt r0 r1) (bvuge r2 r1)))
(define-fun rc () C (award z (bvugt r0 r2) (bvugt r1 r2)))

(echo "Reachable nonuniform two-cent distribution")
(push 1)
(assert (and (= left #x02) (bvugt (base y) #x00) (distinct r0 r1 r2)))
(check-sat)
(get-value (x y z d s left r0 r1 r2 a b c))
(pop 1)

(echo "Find a single input falsifying both controls")
(push 1)
(assert (and (bvugt x #x00) (bvult x y) (bvult y z)))
(assert (distinct d (sum3 (separate x) (separate y) (separate z))))
(assert (and (= d (sum3 ra rb rc)) (not (valid ra rb rc))))
(check-sat)
(get-value (x y z d s left r0 r1 r2 a b c (separate x) (separate y) (separate z) ra rb rc))
(pop 1)

(echo "Any violation by the stable largest-remainder allocation, full bounded domain")
(assert (or (bvugt left #x02) (not (valid a b c))))
(check-sat)
(exit)

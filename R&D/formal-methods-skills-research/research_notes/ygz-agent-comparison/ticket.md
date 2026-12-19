# YGZ · Allocate coupon money to order lines

Ordering persists line DiscountAmount and TotalAmount with precision (18,2).
Today the coupon path can return fractional cents or discount more than the
cart costs. Fix CalculatePrice.CalculateEfficientCart for COUPON only.
This disposable research ticket defines the policy for the experiment.

- Edit only `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Utils/CalculatePrice.cs`.
  Keep public signatures, non-coupon behavior and both other methods intact.
- Each unit price, fixed coupon and supplied cap is nonnegative money in cents
  (at most two fractional digits) up to 9999999999999999.99. The whole
  subtotal fits that range. Quantity is a nonnegative int. Include empty
  carts, zero-value lines and repeated identifiers. Ignore previous discounts.
- FIXED_AMOUNT applies once to the cart. For PERCENTAGE, 0 < v <= 1 means
  v * 100 percentage points. Otherwise v is already points. Inputs range
  from 0 to 100 with up to twelve fractional digits. Use exact input values.
- Apply a positive cap once, limit the discount to the subtotal, then round
  cart discount once to the nearest cent, half away from zero.
- Split those cents in proportion to line subtotals. Give each line its whole
  cents first, then distribute leftover cents one per line by descending
  exact fractional remainder. Break ties by earlier input position.
  A zero subtotal gets zero. Discounts and payable amounts must be in
  cents, nonnegative, conserved and bounded by their respective subtotals.
- Return a fresh cart and fresh lines. Preserve order, identifiers, prices,
  quantities, promotion metadata, supplied discount type and cap. Preserve
  normalized coupon value on the cart. Each line DiscountValue is its
  effective percentage (100 times allocated discount / line subtotal,
  or 0 for zero subtotal), within 1e-12 percentage point. Preserve inputs.

## Local observation

Run `python -I trial.py probe` for the public batch. Optional extra cases
go in `scratch/cases.json` as a JSON array. Run
`python -I trial.py probe scratch/cases.json`. Each case uses
`[kind, value, cap, [[unitPrice, quantity, key], ...]]`.
Kinds are F (fixed), P (percentage) and E (legacy event fixed).
Use quoted decimal strings in currency units or percentage input units.
A missing cap is JSON null. See public.json. The tool builds the real
Shared project offline, observes its methods and saves each batch.
It does not decide correctness. Include any additional reasoning in
your reply. Keep the work local. No unit tests or dependency changes.

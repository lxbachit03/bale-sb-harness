# Coupon and order state

## Scope

[Ticket](ticket.md). Local pilot only. Owner unverified.

## Review Record

2026-12-15, detached b144931. Reviewed CouponConfiguration, OrderConfiguration
and OrderItemConfiguration in the two Infrastructure projects.

## Entity and Schema Inventory

Discount persists coupon ID, type, available count, expiry and active
state. Ordering persists the order ID and recalculated line and order totals.

## Relationships

Cart promotion ID identifies the coupon. OrderId is the logical delivery
key for this pilot. Keep an original stock count for comparison.

## Enum Definitions

Use named PERCENTAGE and FIXED_AMOUNT under promotion COUPON. Only use
eligible ACTIVE coupons. Do not infer type from SmartEnum numeric equality.

## Missing or Unverified Schema Facts

Use source EF models. Deployed migrations and cross-service recovery are unverified.

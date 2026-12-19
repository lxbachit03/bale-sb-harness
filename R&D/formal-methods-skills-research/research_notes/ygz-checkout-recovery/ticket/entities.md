# Checkout state

## Scope

[Ticket](ticket.md) TBD. Owner unverified.

## Review Record

Reviewed BasketRepository, the Marten identity configuration,
CouponClaims and OrderDbContext on 2026-12-15 at b144931 plus pilot patches.

## Entity and Schema Inventory

ShoppingCart uses UserEmail. Discount stores coupon_claims keyed by order ID.
Ordering uses the order ID primary key.

PendingCheckout uses OrderId as a document key. It contains the request
fingerprint, prepared response, original selected items and durable delivery
data. The coupon receipt adds a replay payload and the next scan time.

## Relationships

A checkout must bind its owner, order and selected cart snapshot.

## Enum Definitions

The existing claim states are held, confirmed and released.
The client sees Pending, Confirmed or Failed.

## Missing or Unverified Schema Facts

Use only temporary databases. No production schema assumption.

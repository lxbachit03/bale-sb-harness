# Coupon Discount entities

## Scope

[Ticket](ticket.md) TBD. Owner unverified. No attachments.

## Review Record

Reviewed 2026-12-15 at detached `b144931`. See
`Services/Discount/YGZ.Discount.Infrastructure/Persistence/Configurations/CouponConfiguration.cs`,
`Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs` and
`Services/Basket/YGZ.Basket.Domain/ShoppingCart/ShoppingCart.cs`.

## Entity and Schema Inventory

The EF model stores the discount type by name. A coupon carries a value
and optional maximum. Basket totals use decimal arithmetic.

## Relationships

A selected basket can have multiple lines and units. A coupon is applied
to the subtotal of the selected lines in this experiment.

## Enum Definitions

`EDiscountType` has UNKNOWN, PERCENTAGE and FIXED_AMOUNT members.
Their persisted names are distinct. The protobuf enum is a separate type.

## Missing or Unverified Schema Facts

Deployed database versions and currency rounding rules remain unverified.

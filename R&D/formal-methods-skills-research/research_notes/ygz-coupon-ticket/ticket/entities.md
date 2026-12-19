# Coupon Quantity entities

## Scope

[Ticket](ticket.md) TBD. Product owner unverified. No attachments.

## Review Record

Reviewed 2026-12-15 at detached `b144931`. Under `Services/Discount/`,
read `YGZ.Discount.Infrastructure/Persistence/Migrations/DiscountDbContextModelSnapshot.cs:30-100`,
`Persistence/Configurations/CouponConfiguration.cs` in the same project
and `YGZ.Discount.Domain/Coupon/Coupon.cs`.

## Entity and Schema Inventory

The table `Coupons` has a UUID key. `Stock` is the original integer count.
`AvailableQuantity` starts equal to it. `IsDeleted` is a Boolean and
`ExpiredDate` may be absent. Preserve other columns and rows.

## Relationships

Only a single coupon row participates in each operation.

## Enum Definitions

`DiscountState` stores the member name. The shared `EDiscountState`
members ACTIVE, INACTIVE, EXPIRED, INSUFFICIENT_STOCK and UNKNOWN all
have numeric value zero. Use names for this experiment.

## Missing or Unverified Schema Facts

Deployed schemas are unverified. The replay uses the source EF model.

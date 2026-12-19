# Coupon Discount API

## Scope

[Ticket](ticket.md) TBD. Owner unverified. No attachments.

## Review Record

Reviewed 2026-12-15, detached `b144931`. See
`Services/Discount/YGZ.Discount.Grpc/Protos/discount.proto` lines 27 and 58,
`GrpcServices/DiscountService.cs` in the same project, and
`Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Contracts/Baskets/GetBasketResponse.cs`.

## API Inventory

`GetCouponByCodeGrpc` maps a coupon code to `CouponModel`. Its
`discount_type` is enum field 7 and `discount_value` a wrapped double
in field 8. The wire numbers 1 and 2 indicate percentage and fixed.
The two Basket queries expose the coupon, amount and total. The regular
and blockchain checkout commands calculate totals before side effects.

## Data Preparation Decision

Use synthetic eligible coupon records, in-process calls and protobuf bytes.
Use synthetic catalog and basket responses. No payment or event dispatch.

## Missing or Unverified APIs

Network transport, actual payment and order integration are outside scope.

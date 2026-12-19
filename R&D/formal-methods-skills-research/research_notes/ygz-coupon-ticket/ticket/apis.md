# Coupon Quantity API

## Scope

[Ticket](ticket.md) TBD, product owner unverified. YGZ Discount at detached
`b144931`. No attachments.

## Review Record

Reviewed 2026-12-15. In `Services/Discount/YGZ.Discount.Grpc/`, read
`Protos/discount.proto:38,159,214`, `GrpcServices/DiscountService.cs:141`
and the two mapping files for coupons and booleans.

## API Inventory

`UseCouponGrpc` takes `UseCouponRequest.coupon_id` and returns
`BooleanResponse.is_success`. The service sends the command through
MediatR and maps its Boolean value. Remote availability and external
authorization were not evaluated.

## Data Preparation Decision

Use distinct synthetic UUIDs in a disposable database. No external requests.

## Missing or Unverified APIs

Remote transport is outside this experiment. The in-process service
boundary supplies the observable result.

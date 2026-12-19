# Checkout and delivery

## Scope

[Ticket](ticket.md). Experimental owner unverified. No attachments.

## Review Record

2026-12-15. Detached b144931 with both predecessor patches. Reviewed
`Services/Discount/YGZ.Discount.Grpc/Protos/discount.proto`, both Basket
checkout commands and `Services/BuildingBlocks/YGZ.BuildingBlocks.Messaging/IntegrationEvents/BasketService/BasketCheckoutIntegrationEvent.cs`.

## API Inventory

GetCouponByCodeGrpc returns the coupon ID and pricing fields. UseCouponGrpc
takes the ID and returns Boolean success. Basket creates a checkout event
carrying an OrderId, a cart with totals and promotion metadata, and line items.
Ordering maps the message to CreateOrderCommand.

## Data Preparation Decision

Use isolated PostgreSQL and synthetic checkout commands. Capture and replay
messages locally. No external traffic or actual payments.

## Missing or Unverified APIs

The production broker, deployed transport and provider callbacks are unverified.

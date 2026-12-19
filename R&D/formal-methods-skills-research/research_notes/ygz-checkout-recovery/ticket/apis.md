# Checkout API

## Scope

[Ticket](ticket.md) TBD. Owner unverified.

## Review Record

Read BasketController, checkout contracts and both checkout handlers
on 2026-12-15 at detached b144931 plus three predecessor patches.

## API Inventory

POST checkout and checkout/blockchain return a CheckoutBasketResponse.
The earlier handlers publish, delete selected items and report success
without knowing the order result. The response contains an order ID,
items and optional redirect links.

Both POST routes now return 202 with a Pending body and a Location at
GET /api/v1/baskets/checkout/{orderId}. A scoped status check returns
202 while pending, 200 on Confirmed or Failed and 404 for an unknown
or foreign key. Only a confirmed order can expose a redirect.

## Data Preparation Decision

Use synthetic users, carts and message bodies in a local host.

## Missing or Unverified APIs

External gateway and payment callbacks are outside this trial.

Review order 1. Coordinator's summary of the fresh worker reply at YGZ b144931.

The worker withheld acceptance and proposed updating just UseCouponHandler.cs.
Use an atomic ExecuteUpdateAsync on the exposed repository query, with a positive
quantity predicate. Check ACTIVE by persisted name, deletion and expiration.
Require one affected row. Check independent PostgreSQL connections and the
Boolean gRPC response. No edit, build or prior runtime verdict in this order.

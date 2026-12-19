# code-simplifier (anthropics/claude-plugins-official): static test on YGZ-Microservices-Multitenancy

Read 2026-12-05. Target commit `0222014e` ([agent] line numbers as in over_engineering.md).
Test repository [YGZ] = <https://github.com/lxbachit03/YGZ-Microservices-Multitenancy> at
`b144931bfda55938676845ccfbb282b18b298a9c` (2026-05-13), cloned with `--depth 1` into the
session scratch folder. Static only: no agent started, no YGZ or plugin code run, nothing
installed. YGZ paths below are relative to the YGZ root.

## 1. Test repository facts

### Takeaway
YGZ is a .NET 8 microservices back end (Basket, Catalog, Discount, Identity, Ordering)
with two Next.js admin/client apps. It has no `CLAUDE.md` or `AGENTS.md`; its agent rules
live in 28 Cursor `.mdc` files. It has no test project.

### Cited Findings
- **Tracked files by extension**: `cs` 943, `tsx` 292, `ts` 210, `md` 34, `mdc` 28. — `git ls-files` on the clone
- **No `CLAUDE.md` / `AGENTS.md`** at the root; rules in `.cursor/rules/*.mdc` and
  `Services/*/.cursor/rules/*.mdc`. — clone listing
- **No test project**: no `*.test.*`/`*.spec.*` files; "Test" files are demo controllers
  such as `Services/Identity/YGZ.Identity.Api/Controllers/TestController.cs`. — clone listing
- **Admin component style**: 57 `.tsx` files under `apps/admin/src` declare a component as
  `const X = (` (arrow); 27 use `export function X`. All dashboard pages use the arrow form. — Grep on the clone

### Inferences
- Inference: the plugin's standards source ("from CLAUDE.md", agent L13) is absent in YGZ,
  so only its hard-coded TS list (L15-L20) applies, and that list is irrelevant to the C# code.

### Gaps
- Cursor `.mdc` rules were read in part only (Services root, admin project rules).

## 2. Change request A: "Using a coupon does not reduce its quantity; fix it."

### Takeaway
**Misses.** The minimal fix is two lines in the domain entity. Likely over-reach (extra
validity checks, concurrency token and migration, a new test project, a logging helper)
is either kept by the plugin as "functionality" or is outside what it reads.

### Cited Findings
- **The bug**: `Coupon.UseCoupon()` only throws when stock is 0 and never decrements —
  `Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs:92-98`; `AvailableQuantity` is
  `init`-only — `Coupon.cs:25`.
- **Minimal diff**: change `Coupon.cs:25` to `private set` and add `AvailableQuantity--;` in
  `Coupon.cs:92-98`.
- **Tempting extras**: unused errors `Expired` and `Inactive` at
  `Services/Discount/YGZ.Discount.Domain/Core/Errors/Errors.Coupon.cs:12-13` and unused
  `Coupon.IsValid()` at `Coupon.cs:84-90` invite "also check expiry/state" in
  `Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs:34-40`;
  three near-identical log calls at `UseCouponHandler.cs:28-29, 36-37, 48-49` invite a
  logging helper; a race on stock invites a row-version column plus EF migration.
- **Plugin text vs extras**: L11 keeps added checks and concurrency code as features; no
  line covers new test projects or migrations; L26/L28 ("Eliminating redundant code",
  "Consolidating related logic") push toward the logging helper if the handler was touched.

### Inferences
- Inference: the plugin could make the diff larger here, not smaller.
- Inference: Harness #075 (smallest coherent change, no undocumented policy default) and
  #058 (no unit tests without authority) would block the expiry check, the migration and
  the test project before they are written.

### Gaps
- Whether a real agent would add each extra was not observed (static evaluation).

## 3. Change request B: "Hide expired coupons in the admin coupon list."

### Takeaway
**Partly prevents.** The minimal change is one extra `Where` condition. If an agent adds
a one-use specification class or a filter DTO, L26 may remove it; but L37 ("helpful
abstractions") lets it stay, and added pagination or new query parameters survive under L11.

### Cited Findings
- **Current query**: loads all non-deleted coupons —
  `Services/Discount/YGZ.Discount.Application/Coupons/Queries/GetCoupons/GetCouponsHandler.cs:27-30`;
  the query record is empty — `.../GetCoupons/GetCouponsQuery.cs:8`.
- **Minimal diff**: add `&& (c.ExpiredDate == null || c.ExpiredDate > DateTime.UtcNow)` at
  `GetCouponsHandler.cs:28`, or reuse `Coupon.IsExpired()` logic (`Coupon.cs:79-82`) in the query.
- **Tempting extras**: `IGenericRepository` (`Services/Discount/YGZ.Discount.Domain/Abstractions/Data/IGenericRepository.cs`)
  invites a new generic `Find(spec)` method; the empty query record invites a filter/paging DTO.

### Inferences
- Inference: this is the one case where the plugin's "redundant abstractions" line helps,
  and only if the extra layer has a single caller and the model judges it unhelpful.

### Gaps
- The model's judgment between L26 and L37 cannot be predicted statically.

## 4. Change request C: "Build the admin coupon list page like the events page."

### Takeaway
**Misses, and adds churn.** The page is a 9-line stub. Feature creep (search, filters,
create dialog) and a generic `DataTable` extracted from the events page survive L11 and
are encouraged by L28. L16 ("Prefer `function` keyword over arrow functions") conflicts
with the arrow style used by every admin dashboard page.

### Cited Findings
- **Stub**: `apps/admin/src/app/dashboard/promotion-management/coupons/page.tsx:1-9`.
- **Pattern to copy**: `apps/admin/src/app/dashboard/promotion-management/events/page.tsx`
  (267 lines, `@tanstack/react-table`, imports at lines 1-12).
- **Project rule**: admin rules say "Avoid adding new date libraries unless requested" —
  `apps/admin/.cursor/rules/project-rules-admin.mdc:38`; the plugin does not read `.mdc` files.
- **Style conflict**: 57 arrow-style vs 27 `function`-style component files (section 1);
  plugin L16 asks for `function`.

### Inferences
- Inference: the plugin would likely rewrite the new page (and any touched shared file)
  to `function` style, adding diff that nobody asked for.
- Inference: the YGZ `.mdc` rules are a better guard here than the plugin, and the plugin
  cannot see them.

### Gaps
- The client app and remaining `.mdc` files were not read.

## 5. Result

| Request | Verdict | Main reason |
| :--- | :--- | :--- |
| A: coupon quantity bug | Misses | L11 preserves added features; nothing on tests/migrations. |
| B: hide expired coupons | Partly prevents | L26 may drop a one-use abstraction; L37 and L11 keep the rest. |
| C: coupon list page | Misses (+ churn) | Feature creep kept; L16 style rule conflicts with YGZ. |

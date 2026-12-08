---
name: shopify-one-auth-link
description: New Shopify store = ONE CLI approve link with the full scope list from the skill; never ask for access twice. Trigger phrase "New store: xxxx.myshopify.com, connect with full access"
metadata:
  type: feedback
---
Ask for Shopify access only ONCE per store, with every scope at once (the full SCOPES list in `.claude/skills/shopify-store-build/SKILL.md` section 1). Never ask for the minimum now and add more later.

**Why:** on Holy Glow (2026-12-03) I asked for access three times (base scopes, then locations/policies/discounts, and so on). The operator was annoyed: their only jobs are opening the store, the domain and Shopify Payments.

**How to apply:** when the operator says **"New store: xxxx.myshopify.com, connect with full access"**:
1. Run the auth with the full SCOPES list through the shim.
2. If the CLI rejects a scope name, fix it before sending the link.
3. Send exactly one approve link.

If something is still missing later, work around it. If that's impossible, bundle every missing scope into a single re-auth and explain why.

Related: [[store-build-defaults]], [[store-no-zendrop-no-meta-ads]]

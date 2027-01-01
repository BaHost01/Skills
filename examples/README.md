# Example contracts

These examples are intentionally small, first-party Luau modules to adapt to an existing Rojo or Studio project. They are not a complete framework, and have not been run through Studio or luau-lsp in this repository.

| Example | Purpose | Required tests |
|---|---|---|
| luau/TokenBucket.luau | Server request limiter with injected clock | Burst, refill, independent players, cleanup |
| luau/AttackIntent.luau | Bounded intent parsing | Invalid types, unknown keys, NaN, replay (caller) |
| luau/EffectCodec.luau | Fixed-size cosmetic buffer | Round trip, malformed lengths, invalid IDs, out-of-order handling (caller) |

Only the server decides gameplay effects. Never expose authoritative mutations through these examples without authorization, validation and appropriate transaction handling. Integrate into a private test place before production use.

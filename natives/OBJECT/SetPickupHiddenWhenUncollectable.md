---
ns: OBJECT
confidence: rage.tools exe-ghidra-medium-official
---
## SET_PICKUP_HIDDEN_WHEN_UNCOLLECTABLE

```c
// 0x9EA506425251CEF5
void SET_PICKUP_HIDDEN_WHEN_UNCOLLECTABLE(Entity pickup, BOOL toggle);
```

## Parameters
* **pickup**:
* **toggle**:

## Research
```json
{
 "rva": "0x04C178D0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Pickup resolver/component shared with BLOCK_PICKUP_FROM_PLAYER_COLLECTION and HIDE_PORTABLE_PICKUP_WHEN_DETACHED; toggles bit 0x400000 of the 64-bit pickup flag word +0x28 and refreshes visibility; official name sorts in the Hide..SetPickupNotLootable window",
 "estimate": "OBJECT::SET_PICKUP_HIDDEN_WHEN_UNCOLLECTABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (pickup object, bool) -> 144c19180: pickup resolver 1459ac220, pickup component 140adfb80, flag setter 141b6fbe0(comp, 0x16, bool) on the 64-bit flag word +0x28 (BLOCK_PICKUP_FROM_PLAYER_COLLECTION uses 0x2B, HIDE_PORTABLE_PICKUP_WHEN_DETACHED 0x2E); the GTA V name fits the bracket HIDE_PORTABLE_PICKUP_WHEN_DETACHED < it < SET_PICKUP_NOT_LOOTABLE, is untaken and has the (Pickup, BO"
}
```

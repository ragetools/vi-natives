---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SAVED_BIT_OF_COMPOUND

```c
// 0x1BBEB270B8C1C77B
void _SET_SAVED_BIT_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15DD0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_SAVED_BIT_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, index): thunk_FUN_142afb230 -> compound record FUN_142afa5f0, bitset +0x60 or= 1<<index (never cleared); shared calls it when index >= 0, else 3DC7(hash, 1); must sort after _SET_ROUTE_IN_GPS_SLOT_ENABLED and before SET_SCRIPT_GFX_DRAW_ORDER; noun a guess"
}
```

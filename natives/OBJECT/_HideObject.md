---
ns: OBJECT
confidence: rage.tools estimate low
---
## _HIDE_OBJECT

```c
// 0x832176EF02C98921
void _HIDE_OBJECT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C14070",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_HIDE_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object (14133bbd0) -> component 144dd11e0 +0x304 bit 29 = bool; callers set 1 during DELETE_OBJECT / REMOVE_BLIP cleanup; the bracket HAS_OBJECT_BEEN_BROKEN..IS_COMMERCE_DATA_FETCH_IN_PROGRESS limits the verb; the effect of the bit is not identified",
 "scripthook_vi_guess": "HIDE_PORTABLE_PICKUP_WHEN_DETACHED",
 "scripthook_vi_confidence": "inferred-medium"
}
```

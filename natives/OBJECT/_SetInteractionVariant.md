---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_INTERACTION_VARIANT

```c
// 0x95D7E0D259589299
void _SET_INTERACTION_VARIANT(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3450",
 "calls": 79,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_INTERACTION_VARIANT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, hash/int) -> FUN_1444ee2f0: object component 0x22 (FUN_140a0aa60, added via FUN_14052a0c0 id 0x22) +0x300 via FUN_1440ce5d0, applied to type-4 entities through FUN_142bf7a40; scripts pass the index given to SET_OBJECT_TINT_INDEX or hash literals (0x8C703474 x13); guess"
}
```

---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_BEHAVIOUR_FLAG

```c
// 0xF3A1FCE55EB613D3
void _SET_ENTITY_BEHAVIOUR_FLAG(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C131B0",
 "calls": 76,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_BEHAVIOUR_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, flag index, BOOL): sets/clears bit index of the bitset +0x10 of component 0x38 (FUN_143c27df0, created via FUN_14052a0c0 type 0x38); scripts pass 1, 5, 6, 7; game code also sets bit 7 (FUN_1420da850); nothing names the bitset"
}
```

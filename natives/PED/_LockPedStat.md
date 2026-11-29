---
ns: PED
confidence: rage.tools estimate low
---
## _LOCK_PED_STAT

```c
// 0x75136DAA2702537E
void _LOCK_PED_STAT(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD2670",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_LOCK_PED_STAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_142b849d0: component 0x15 present, character id from component 0x12 +0x58 checked by FUN_1427c8790, then FUN_142778b60(id, ped, 0, 1); one call; noun is a guess"
}
```

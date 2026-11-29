---
ns: PED
confidence: rage.tools estimate low
---
## _CHECK_PED_COMBAT_STATE

```c
// 0x6428F39CE8F198F5
BOOL _CHECK_PED_COMBAT_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC7620",
 "calls": 114,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_CHECK_PED_COMBAT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, n 0..3) -> FUN_144f47310: bit n+7 of the bitset at FUN_1450bd950 +0x10; used beside IS_PED_IN_COMBAT and TASK_COMBAT_HATED_TARGETS; sorts after _CHANGE_PED_STAMINA; model-estimate name"
}
```

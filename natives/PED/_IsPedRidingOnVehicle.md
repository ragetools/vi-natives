---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_RIDING_ON_VEHICLE

```c
// 0x715BFA1C508041A0
BOOL _IS_PED_RIDING_ON_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0800",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_RIDING_ON_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_145e53540(ped): component FUN_144eda820 (IS_PED_CUFFED reads bit 3 of its +0x10) byte +0x12 bit 6; scripts use it as an alternative to IS_PED_ON_VEHICLE and then read 0xBE6D's vehicle; sorts IS_PED_LOOKING_AT_COORD < it < IS_PED_RUNNING_TASK_ITEM_INTERACTION"
}
```

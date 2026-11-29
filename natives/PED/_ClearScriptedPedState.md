---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_SCRIPTED_PED_STATE

```c
// 0x08584BD1E6D5028F
void _CLEAR_SCRIPTED_PED_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8950",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_SCRIPTED_PED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_1406295b0(ECS id) -> FUN_1411b95a0: vfunc +0x18 on the slot indexed by byte +0x20, deletes the object at +0x18, sets +0x20 = -1 (resets an active state object); scripts call it while releasing peds, right before CLEAR_PED_TASKS; sorts before CLONE_PED_ALT"
}
```

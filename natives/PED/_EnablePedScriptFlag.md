---
ns: PED
confidence: rage.tools estimate low
---
## _ENABLE_PED_SCRIPT_FLAG

```c
// 0xED711D804A7D349C
void _ENABLE_PED_SCRIPT_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044BDD00",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ENABLE_PED_SCRIPT_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f6fb0(ped, bool) -> FUN_140733830(+0x9C, 5, bool): sets flag 5 of a per-entity flag set; called (ped,1) right before TASK_CLEAR_LOOK_AT and 0xA3AE, (ped,0) to restore; flag meaning unknown"
}
```

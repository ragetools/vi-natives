---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_KEEP_SCENARIO_STATE

```c
// 0x7D90D2B4E5F7B682
void _SET_PED_KEEP_SCENARIO_STATE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB9A0",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_KEEP_SCENARIO_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): ped component 0x40 (FUN_144ef6280), FUN_142d9eee0 stores the bool at +0x18c and notifies when a derived state changes; set after TASK_START_SCENARIO_AT_POSITION and around _HIDE_PED_WEAPONS on the player; meaning unknown; bracket unordered"
}
```

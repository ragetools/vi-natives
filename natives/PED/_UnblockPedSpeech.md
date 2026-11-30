---
ns: PED
confidence: rage.tools estimate low
---
## _UNBLOCK_PED_SPEECH

```c
// 0x6D7347397E589D74
void _UNBLOCK_PED_SPEECH(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDC8C0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_UNBLOCK_PED_SPEECH",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bddab0: FUN_141223540(id,1) gets or creates a ped sub-object (+0x1f38) and zeroes its +0x198. Called after CLEAR_PED_TASKS_IMMEDIATELY/_CLEAR_VEHICLE_TASKS and before new anims; what +0x198 holds is unknown."
}
```

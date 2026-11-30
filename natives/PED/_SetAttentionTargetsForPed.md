---
ns: PED
confidence: rage.tools estimate low
---
## _SET_ATTENTION_TARGETS_FOR_PED

```c
// 0xC9B528B5CB1222A6
void _SET_ATTENTION_TARGETS_FOR_PED(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD59E0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ATTENTION_TARGETS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, ped array) -> 144be3b50: decision-maker component 144fdf400 stores up to 3 resolved peds of the script array at +0xD68 (stride 0x10, count +0xD98); scripts pass {PLAYER_PED_ID()} or a list of drivers before TASK_VEHICLE_DRIVE_WANDER"
}
```

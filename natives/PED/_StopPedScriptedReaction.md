---
ns: PED
confidence: rage.tools estimate low
---
## _STOP_PED_SCRIPTED_REACTION

```c
// 0x16CFD25ABCDDB94E
void _STOP_PED_SCRIPTED_REACTION(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A95980",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_STOP_PED_SCRIPTED_REACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144a9a800: 142f61550 -> 142da49f0 on ped component 0x20043, then clears bit 2 of component 144ef6280 +0x4c; the inverse of 0x0C19 (same programs, same blackboard bool); sorts after 0x528B, before 0x2D33 and _STOP_VEHICLE_HORN"
}
```

---
ns: PED
confidence: rage.tools estimate low
---
## _START_PED_SCRIPTED_REACTION

```c
// 0x0C193C41D7E53FD3
void _START_PED_SCRIPTED_REACTION(Entity p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A95800",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_START_PED_SCRIPTED_REACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool, int) -> 144a9a9c0: 142f61520 gets or adds ped component 0x20043 and calls 142da6770(comp, int); when that succeeded and the bool is set, component 144ef6280 +0x4c |= 4; calls pass (ped,1,-1) and 5000 beside GET/_SET_PED_BLACKBOARD_BOOL 0x8C27EB3D and SET_PED_CONFIG_FLAG 917/739; 0x16CF undoes it; words guessed"
}
```

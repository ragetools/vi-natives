---
ns: PED
aliases: ["_GET_TRAFFIC_REACTION_FLAG"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_SPORTS_PED_FLAG

```c
// 0xBC06F313686F26B2
BOOL _GET_SPORTS_PED_FLAG(Ped p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x04A85E20",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "CPed component (same as _GET_SPORTS_PED_DATA/_SET_SPORTS_PED_FLAG) +0x5c bit test by index; scripts compare result then call _SET_SPORTS_PED_FLAG(ped, 3, v) with the same index: getter of that setter.",
 "estimate": "PED::_GET_TRAFFIC_REACTION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CPed, bit index -> bit test of component 14520f7a0 +0x5c; its setter 0xE56DFA02B0C7B1A4 (ped, bit, bool) lies between SET_RANDOM_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME and SET_TRAIN_CRUISE_SPEED, so both fit TRAF < TRAIN; REACTION is the earlier estimate"
}
```

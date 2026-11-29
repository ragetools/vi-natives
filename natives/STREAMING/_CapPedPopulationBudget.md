---
ns: STREAMING
confidence: rage.tools estimate low
---
## _CAP_PED_POPULATION_BUDGET

```c
// 0x4A6B5CCCEFA7811A
void _CAP_PED_POPULATION_BUDGET(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCDCE0",
 "calls": 62,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_CAP_PED_POPULATION_BUDGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143ceab60: true -> 1441f8da0 sets +0xa8 = 0, +0xec = 1 on the script population/streaming settings singleton 14510c780 (same object as SET_VEHICLE_POPULATION_BUDGET +0xac and SET_FAR_DRAW_VEHICLES +0xdb); false -> 1441f8dd0 resets +0xa8 = -1, +0xd6, +0xec; called with SET_FOLLOW_PED_CAM_VIEW_MODE at cutscene-like starts; ped-budget reading of +0xa8 is a guess"
}
```

---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _SET_PED_SCENARIO_EXIT_BLEND

```c
// 0x58A5FA329C21404B
void _SET_PED_SCENARIO_EXIT_BLEND(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04462270",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "UNKNOWN::_SET_PED_SCENARIO_EXIT_BLEND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float): ped component class 6 (14100fa50) +0x12c = float, sets bit 0 of +0x130; values -1/0/0.25/1; between SET_HD_AREA and SET_PED_SHOULD_PLAY_COMBAT_SCENARIO_EXIT; the field's meaning is unknown"
}
```

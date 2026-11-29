---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_SCENARIO_POINT_CURRENT_FLAG_FOR_PED

```c
// 0xCEB14B6206CCE4C5
BOOL _GET_SCENARIO_POINT_CURRENT_FLAG_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445EF30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_SCENARIO_POINT_CURRENT_FLAG_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: 1444834a0 takes the ped's current scenario type (144feb630) and returns bit 5 of its scenario info byte +0x34 (144f1ba00), true without a ped; one call ignores the result; meaning of the bit unknown"
}
```

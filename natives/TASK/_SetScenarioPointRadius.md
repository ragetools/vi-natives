---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_SCENARIO_POINT_RADIUS

```c
// 0xA8D808BA0CA20D9C
void _SET_SCENARIO_POINT_RADIUS(Any p0, Any p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04462930",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_SET_SCENARIO_POINT_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scenario point, float): 141930a50 lookup then 1433e6310(point, float); scripts pass -1.0 (default); RADIUS from the model estimate, the field is not identified"
}
```

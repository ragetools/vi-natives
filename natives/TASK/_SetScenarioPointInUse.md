---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_SCENARIO_POINT_IN_USE

```c
// 0x9AC9E12458B86049
void _SET_SCENARIO_POINT_IN_USE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044628E0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_SET_SCENARIO_POINT_IN_USE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scenario point, bool): when bit 27 of +0x50 changes sets it to !bool and on true calls 143b77af0(point); scripts pass 0 on newly created points and 1 together with 0x43E8; wording from the model estimate"
}
```

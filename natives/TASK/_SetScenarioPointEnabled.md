---
ns: TASK
aliases: ["_SET_SCENARIO_POINT_IN_USE"]
confidence: rage.tools estimate low
---
## _SET_SCENARIO_POINT_ENABLED

```c
// 0x9AC9E12458B86049
void _SET_SCENARIO_POINT_ENABLED(Entity p0, BOOL p1);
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
 "estimate": "TASK::_SET_SCENARIO_POINT_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Scenario point lookup; when bit 27 of +0x50 changes stores !toggle, and on true re-registers the point spatially (1452c6a60/1404bdf60); scripts pass 0 on fresh points or before _GET_PED_USING_SCENARIO_POINT"
}
```

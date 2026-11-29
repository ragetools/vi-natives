---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_PROP_AT_SCENARIO_POINT

```c
// 0x7B50C4B17652077A
Entity _GET_PROP_AT_SCENARIO_POINT(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445E920",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "TASK::_GET_PROP_AT_SCENARIO_POINT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (point, model hash) -> entity: 145bbd3c0 finds the point (14074a300), asks manager DAT_149df7ad8 (141dc3540) for the object of that model there and returns its handle; scripts compare it with the entity they hold after GET_SCENARIO_POINTS_IN_AREA"
}
```

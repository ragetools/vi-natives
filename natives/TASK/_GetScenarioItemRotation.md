---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_SCENARIO_ITEM_ROTATION

```c
// 0x19D25903B1E4B747
BOOL _GET_SCENARIO_ITEM_ROTATION(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445EDE0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_GET_SCENARIO_ITEM_ROTATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (point, &vec) -> bool: 1420f3480 copies the first 16 bytes of the same type-11 extension record as AFE1; on false scripts use (0,0,_GET_SCENARIO_POINT_HEADING), so it is a rotation; noun guessed"
}
```

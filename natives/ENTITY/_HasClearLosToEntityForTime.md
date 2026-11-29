---
ns: ENTITY
confidence: rage.tools estimate low
---
## _HAS_CLEAR_LOS_TO_ENTITY_FOR_TIME

```c
// 0xA82B4234B92EEF97
BOOL _HAS_CLEAR_LOS_TO_ENTITY_FOR_TIME(Entity p0, Entity p1, int p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BCECD0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ENTITY::_HAS_CLEAR_LOS_TO_ENTITY_FOR_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity a, entity b, int ms, float) -> component FUN_1451e6790(a) +0x10 query FUN_1418e02c0(b, ms, float); script passes 3000; earlier estimate HAS_LINE_OF_SIGHT_TO_ENTITY_FOR_TIME reworded to sort before _HAS_EMOTIONAL_PRESET_LOADED"
}
```

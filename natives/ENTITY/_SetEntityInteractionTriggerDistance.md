---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_TRIGGER_DISTANCE

```c
// 0x4773360D08FBE3F7
void _SET_ENTITY_INTERACTION_TRIGGER_DISTANCE(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C14250",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_TRIGGER_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, slot<4, float): FUN_142ff2900 -> FUN_1440ca8b0 stores the float at +0xa8+slot*4 of component 0x22 (negative goes to a reset path 142ff2a00); literals 2.0, 2.5, 20.0 look like ranges"
}
```

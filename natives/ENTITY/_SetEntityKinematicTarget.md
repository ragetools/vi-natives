---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_KINEMATIC_TARGET

```c
// 0xEE259D14CBC7301B
void _SET_ENTITY_KINEMATIC_TARGET(Entity p0, Vector3 p1, float p2, float p3, float p4, float p5, float p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03C14490",
 "calls": 1,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_KINEMATIC_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, vector, float x4, int): FUN_143c26490 gets or adds component 0x25 (FUN_144faf160, FUN_14052a0c0 id 0x25) and builds a rotation matrix from the four floats as a quaternion with the vector as position; airportheistfinale calls it once after SET_ENTITY_DYNAMIC(v,0), and 4701 ends it; bracket SET_ENTITY_IS_TARGET_PRIORITY.._SET_ENTITY_LIGHTS_ENABLED"
}
```

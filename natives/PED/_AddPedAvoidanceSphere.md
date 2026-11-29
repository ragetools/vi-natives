---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_PED_AVOIDANCE_SPHERE

```c
// 0xEB4BDA9D2F48B992
void _ADD_PED_AVOIDANCE_SPHERE(float p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C04C40",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ADD_PED_AVOIDANCE_SPHERE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (x, y, radius 30): 142feb480 writes centre, radius, radius^2 into a 5-slot ring at 147f00c90; remover 0xEC8F (143c29680 -> 142feb500) sorts REMOVE_PARTICLE_FX < x < REMOVE_SHOCKING_EVENT_SPAWN_BLOCKING_AREAS; consumer 1401de0d0 not read; noun is a guess"
}
```

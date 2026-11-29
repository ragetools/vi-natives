---
ns: MISC
confidence: rage.tools estimate medium
---
## CLEAR_AREA_OF_PEDS

```c
// 0x13EF4B1E67AE2185
void CLEAR_AREA_OF_PEDS(Vector3 p0, float p1, BOOL p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04BC77D0",
 "calls": 7,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "MISC::CLEAR_AREA_OF_PEDS",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: GTA V name, untaken, sorts in CHANGE_PED_STAMINA..CLEAR_FACIAL_IDLE_ANIM_OVERRIDE after 0xBE80 (CLEAR_ALL_) and before 0xAB23 (CLEAR_C); (vec3, radius, bool, bool, bool) -> 145b84460 walks peds (component 144ef6280, health state 144e23920) in range; callers pair it with CLEAR_AREA and REMOVE_PARTICLE_FX_IN_RANGE; the three bools replace GTA V's int flags"
}
```

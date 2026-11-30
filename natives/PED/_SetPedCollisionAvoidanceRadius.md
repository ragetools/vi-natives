---
ns: PED
aliases: ["_SET_PED_CHASE_DISTANCE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_COLLISION_AVOIDANCE_RADIUS

```c
// 0x5024FE6DF99FBFD5
void _SET_PED_COLLISION_AVOIDANCE_RADIUS(Ped p0, float radius);
```

## Parameters
* **p0**:
* **radius**:

## Research
```json
{
 "rva": "0x04BD8610",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Writes a float at +0x310 of a generic ped brain component. Called with 10.0 for heist crew peds right after a path profile is set, suggesting a navigation parameter. | third blind reading agrees: _SET_PED_COLLISION_AVOIDANCE_RADIUS"
}
```

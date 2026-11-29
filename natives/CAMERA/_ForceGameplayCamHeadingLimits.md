---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _FORCE_GAMEPLAY_CAM_HEADING_LIMITS

```c
// 0x85DD325BCE8D9E28
void _FORCE_GAMEPLAY_CAM_HEADING_LIMITS(BOOL p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD0940",
 "calls": 144,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "bracket DOOR_SYSTEM_GET_IS_PHYSICS_LOADED..GET_CAM_COORD; 0x143ce3250(enable, heading, range): enable wraps heading to [-pi,pi], converts range < pi, writes the gameplay director 0x1499fece8 via 0x14420eea0; disable resets director +0xa2c to (2pi, pi); calls (1/0, 6.2832, 3.1416) and (1, GET_ENTITY_HEADING(e), 0)"
}
```

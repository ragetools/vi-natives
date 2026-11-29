---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _SET_LIGHT_DIRECTION

```c
// 0xC0BACCE30B51C3D2
void _SET_LIGHT_DIRECTION(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506930",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(light,vec3) -> FUN_144512450 copies the vector to entry +0x20, dirty +0x80; gamemodes passes the normalised forward row of the light rotation matrix (and the vector from light to player)"
}
```

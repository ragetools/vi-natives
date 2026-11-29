---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _SET_LIGHT_POSITION

```c
// 0x6DE1B7DFF88BCCBE
void _SET_LIGHT_POSITION(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506A80",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(light,vec3) -> FUN_144512390 copies the vector to entry +0x10, dirty +0x80; gamemodes passes the point halfway between camera and player when it creates the light"
}
```

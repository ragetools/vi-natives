---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus
---
## _SET_LIGHT_TANGENT

```c
// 0x36689205015F57C6
void _SET_LIGHT_TANGENT(int light, Vector3 tangent);
```

## Parameters
* **light**:
* **tangent**:

## Research
```json
{
 "rva": "0x04506B30",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(light,vec3) -> FUN_144512330 copies to light entry +0x30, dirty +0x80; gamemodes passes the normalised right axis of the light rotation matrix next to the forward axis given to _SET_LIGHT_DIRECTION | blind second reading: _SET_LIGHT_TANGENT"
}
```

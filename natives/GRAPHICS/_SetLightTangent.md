---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHT_TANGENT

```c
// 0x36689205015F57C6
void _SET_LIGHT_TANGENT(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506B30",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHT_TANGENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light,vec3) -> FUN_144512330 copies to entry +0x30, dirty +0x80; gamemodes passes the normalised row 0 (right axis) of the light rotation matrix next to the forward row given to 0xC0BA"
}
```

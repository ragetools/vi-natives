---
ns: OBJECT
aliases: ["_ACTIVATE_OBJECT_PHYSICS_COMPONENT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ACTIVATE_OBJECT_BUOYANCY

```c
// 0x2A165B97AEDD7CE4
void _ACTIVATE_OBJECT_BUOYANCY(Object p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C12450",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "object -> component 144e98ba0+0xb0 (144e98ba0 shared with SET_OBJECT_ALLOW_LOW_LOD_BUOYANCY): if not active, sets flags and seeds a level from the bounds ((maxZ-minZ)*-0.5+z+0.5), -1.0f; else sets bit 0x10 at +0x307; called on jetski-race props after ACTIVATE_PHYSICS. | third blind reading agrees: _ACTIVATE_OBJECT_BUOYANCY"
}
```

---
ns: OBJECT
confidence: rage.tools exe-behaviour+list
---
## SET_ENTITY_FLAG_SUPPRESS_SHADOW

```c
// 0x022B466821EE9130
void SET_ENTITY_FLAG_SUPPRESS_SHADOW(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16BA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, bool) -> CDynamicEntity (0xB1389614); ushort +0x98 bits 2-3 (the cascade and paraboloid shadow render phases, 0xC) cleared when the bool is true and set when false; GTA V name with (Entity, BOOL), untaken, sorts between SET_ACTIVATE_ and SET_FORCE_OBJECT_THIS_FRAME; RENDER_SMALL_SHADOW would set a render flag, not drop the shadow phases"
}
```

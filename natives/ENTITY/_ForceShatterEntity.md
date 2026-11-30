---
ns: ENTITY
aliases: ["_FORCE_ENTITY_BREAK_APART_FROM_ENTITY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _FORCE_SHATTER_ENTITY

```c
// 0xBE5376C2EC43A6CC
void _FORCE_SHATTER_ENTITY(Entity p0, Entity sourceEntity);
```

## Parameters
* **p0**:
* **sourceEntity**:

## Research
```json
{
 "rva": "0x03C08900",
 "calls": 24,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Sends pickup event 0x37, drops the carriable, takes the fragment inst (144e258f0) and breaks every child (14149a140, as _BREAK_ENTITY_FRAGMENT_AT_BONE), then a direction from the second entity's position. Scripts call it after BREAK_ALL_OBJECT_FRAGMENT_BONES. | adjudicated (A)"
}
```

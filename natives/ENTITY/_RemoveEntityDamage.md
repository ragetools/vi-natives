---
ns: ENTITY
aliases: ["_REMOVE_ENTITY_ATTACHED_ITEMS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REMOVE_ENTITY_DAMAGE

```c
// 0x7D8E439A8AB6C83D
void _REMOVE_ENTITY_DAMAGE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10E30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resurrects/repairs the entity via shared resurrect routine and clears a tracked-entity flag recursively; called right after FIX_OBJECT_FRAGMENT, SET_ENTITY_HEALTH(max) and REMOVE_DECALS_FROM_OBJECT. | third blind reading agrees: _REMOVE_ENTITY_DAMAGE"
}
```

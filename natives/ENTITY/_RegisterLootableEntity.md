---
ns: ENTITY
aliases: ["_REGISTER_PHYSICS_FOR_ENTITY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _REGISTER_LOOTABLE_ENTITY

```c
// 0x588B18CEA936D6EB
BOOL _REGISTER_LOOTABLE_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C10650",
 "calls": 114,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves entity, creates components 0x21 and 0x22 with callbacks unless present (helpers shared with SET_ENTITY_FULLY_LOOTED / DETACH_CARRIABLE_ENTITY and inventory-id natives); scripts call it on props before placing them on the ground. | third blind reading agrees: _REGISTER_LOOTABLE_ENTITY"
}
```

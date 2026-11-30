---
ns: ENTITY
aliases: ["_GET_ENTITY_HELD_OBJECT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_ENTITY_INTERACTING_ENTITY

```c
// 0x32B9C4778D77BFAA
Entity _GET_ENTITY_INTERACTING_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0A0B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "Resolves a dynamic entity and returns the entity ref stored at +0x3D0 of its record; call site compares the player ped's result with a stored entity. | third blind reading agrees: _GET_ENTITY_INTERACTING_ENTITY"
}
```

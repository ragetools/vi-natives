---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_ATTACHED_AT_SLOT

```c
// 0x198C46E39DEC3567
Entity _GET_ENTITY_ATTACHED_AT_SLOT(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C098B0",
 "calls": 109,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "bracket GET_ENTITY_ANIM_CURRENT_TIME..GET_ENTITY_ATTACHED_TO (prefix GET_ENTITY_A); (entity, slotHash) -> entity: reads the entity's attachment info (FUN_144f3ef00) and returns the entity in the named slot (FUN_140545750); scripts loop slot hashes and _DELETE_CARRIABLE or hide what comes back"
}
```

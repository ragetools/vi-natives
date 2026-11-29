---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_MOST_RECENT_DAMAGER

```c
// 0xE956E86716429496
Entity _GET_ENTITY_MOST_RECENT_DAMAGER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0A4C0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(entity) -> entity: 143c2fd80: damage-tracker component 1451e6790 entity +0x80 (the reference at +0x78 that CLEAR_ENTITY_LAST_DAMAGE_ENTITY releases with 1450bc1b0) as a handle; scripts compare it with PLAYER_PED_ID and test its _GET_ENTITY_FACTION; must sort GET_ENTITY_MODEL..2C72"
}
```

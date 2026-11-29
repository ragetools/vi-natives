---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_PED_CRIMES_FOR_FACTION

```c
// 0xD2E370F78B14A944
void _CLEAR_PED_CRIMES_FOR_FACTION(Entity p0, int p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C06460",
 "calls": 113,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "bracket CLEAR_ENTITY_LAST_DAMAGE_ENTITY..CLEAR_TIMECYCLE_MODIFIER; (ped, hash, otherEntity): FUN_142af4e00 -> FUN_142aefcc0 removes the ped's law records of that hash for the entity, then FUN_141e25070(ped) if anything went; the hash (0x11CA4541, or 9AB9EA8A6F0865EC(entity)) is the value 5DC1 returns for an entity, so a faction; beside CLEAR_PLAYER_WANTED_LEVEL; no list name in the bracket fits (C"
}
```

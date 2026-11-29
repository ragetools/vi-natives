---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _UNMARK_ENTITY_AS_PLAYER_TARGET

```c
// 0x68BFF247DAC48441
BOOL _UNMARK_ENTITY_AS_PLAYER_TARGET(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0450A590",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(player, entity CEntity) -> bool via FUN_14450d2f0 -> FUN_1440f92a0: player-info component +0x10e0 object, finds the entity in its u16-counted array (+0x30, count +0x38), removes it and returns whether it was there; treasurehuntercharter calls it beside SET_OBJECT_TARGETTABLE and SET_ENTITY_CAN_BE_TARGETED_WITHOUT_LOS; UNREGISTER_PLAYER_ would sort after the shipped _UNREGISTER_INTERACTION_ON_TRIG"
}
```

---
ns: PLAYER
aliases: ["_SET_ENTITY_NOTICED_BY_PLAYER"]
confidence: rage.tools estimate low
---
## _SET_PARTIAL_LOCKON_ENTITY

```c
// 0x4D5F7DEC800379F1
void _SET_PARTIAL_LOCKON_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506ED0",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PARTIAL_LOCKON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(player,entity) -> FUN_144511ad0: builds a focus/target descriptor (same helpers as TASK_MELEE and _ADD_PLAYER_INTERACTIVE_FOCUS_ON_ENTITY) and posts it, type 9, to the player ped; called while INPUT_INTERACT_LOCKON is down; name constrained to sort before _SET_PARTNER_*"
}
```

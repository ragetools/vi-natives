---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_GENERIC_TARGET_FOR_PLAYER

```c
// 0x45CF7A3B32D3D988
BOOL _REGISTER_GENERIC_TARGET_FOR_PLAYER(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04504B70",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_REGISTER_GENERIC_TARGET_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, entity CEntity) -> bool: FUN_1445147c0 adds the entity once (FUN_1440f8ed0 find, else grow and insert) to the list at player ped component +0x10e0 (FUN_1440f9030); scripts call it after SET_OBJECT_TARGETTABLE / SET_ENTITY_CAN_BE_TARGETED_WITHOUT_LOS and ignore the result; must sort after 0x2C9D (REGISTER_GENERIC_INTERACTIVE_FOCUS) and before 0x8A98"
}
```

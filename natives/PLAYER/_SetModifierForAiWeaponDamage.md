---
ns: PLAYER
aliases: ["_0x78EDA3613BACC1C1", "SET_AI_WEAPON_DAMAGE_MODIFIER"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_MODIFIER_FOR_AI_WEAPON_DAMAGE

```c
// 0x78EDA3613BACC1C1
void _SET_MODIFIER_FOR_AI_WEAPON_DAMAGE(float modifier);
```

## Parameters
* **modifier**:

## Research
```json
{
 "rva": "0x04506CE0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float) -> FUN_144512250 stores global DAT_146d31b54 if 0..1; arcadegamesurvivor saves _GET_MODIFIER_FOR_AI_WEAPON_DAMAGE, calls this with 0 and later restores the saved value: the setter of that getter",
 "estimate": "PLAYER::SET_AI_WEAPON_DAMAGE_MODIFIER",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_LIGHT_DIRECTION < SET_LIGHT_INTENSITY < SET_LIGHT_POSITION < SET_LIGHT_TYPE < SET_AI_WEAPON_DAMAGE_MODIFIER < SET_PARTNER_PLAYER_CHARACTER_HASH < SET_PED_SHOULD_IGNORE_AVOIDANCE_VOLUMES < SET_PLAYER_CAN_LEAVE_PARACHUTE_SMOKE_TRAIL < SET_PLAYER_CAN_PICKUP_HAT; "
}
```

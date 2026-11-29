---
ns: PLAYER
aliases: ["_0x78EDA3613BACC1C1"]
confidence: rage.tools estimate medium
---
## SET_AI_WEAPON_DAMAGE_MODIFIER

```c
// 0x78EDA3613BACC1C1
void SET_AI_WEAPON_DAMAGE_MODIFIER(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506CE0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::SET_AI_WEAPON_DAMAGE_MODIFIER",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_LIGHT_DIRECTION < SET_LIGHT_INTENSITY < SET_LIGHT_POSITION < SET_LIGHT_TYPE < SET_AI_WEAPON_DAMAGE_MODIFIER < SET_PARTNER_PLAYER_CHARACTER_HASH < SET_PED_SHOULD_IGNORE_AVOIDANCE_VOLUMES < SET_PLAYER_CAN_LEAVE_PARACHUTE_SMOKE_TRAIL < SET_PLAYER_CAN_PICKUP_HAT; "
}
```

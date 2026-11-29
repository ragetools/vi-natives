---
ns: PLAYER
aliases: ["_SET_PLAYER_DEFENSE_TYPE_MODIFIER"]
confidence: rage.tools estimate medium
---
## SET_PLAYER_DEFENSE_TYPE_MODIFIER

```c
// 0x1AC032FA6C0B6635
void SET_PLAYER_DEFENSE_TYPE_MODIFIER(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04507DB0",
 "calls": 34,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::SET_PLAYER_DEFENSE_TYPE_MODIFIER",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_PED_SHOULD_IGNORE_AVOIDANCE_VOLUMES < SET_PLAYER_CAN_LEAVE_PARACHUTE_SMOKE_TRAIL < SET_PLAYER_CAN_PICKUP_HAT < SET_PLAYER_CONTROL < SET_PLAYER_DEFENSE_TYPE_MODIFIER < SET_PLAYER_COOPERATE_PROMPT_THIS_FRAME < SET_PLAYER_FORCED_AIM < SET_PLAYER_HAS_DISCOVERED_CHARACTER_NAME_SP < SET_PLAYER_HEALTH_RECHARGE_MULTIPLIER; RDR2 name, not taken, (Player, int, float"
}
```

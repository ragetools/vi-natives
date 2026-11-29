---
ns: PED
aliases: ["GIVE_PLAYER_RAGDOLL_CONTROL"]
confidence: rage.tools estimate low
---
## _GET_WORLD_EVENT_INFO_FOR_PED

```c
// 0xC10B2518DEDEC47C
void _GET_WORLD_EVENT_INFO_FOR_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E88B70",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_GET_WORLD_EVENT_INFO_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &struct) void: component 144ef6380 +0x40, list +0x7d0/+0x7d8, entry 1418b15e0(...,0) copied to struct+8 (143014790); callers read struct +0x28 hashes; near IS_PED_FLEEING and IS_PED_RESPONDING_TO_EVENT; the noun is a guess inside GET_WIND_SPEED..HAS_ADDITIONAL_TEXT_LOADED",
 "scripthook_vi_guess": "GIVE_PLAYER_RAGDOLL_CONTROL",
 "scripthook_vi_confidence": "inferred-medium"
}
```

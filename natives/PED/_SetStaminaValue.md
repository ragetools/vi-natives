---
ns: PED
aliases: ["SET_SCRIPTED_ANIM_SEAT_OFFSET"]
confidence: rage.tools estimate low
---
## _SET_STAMINA_VALUE

```c
// 0xD9020AF1FD9C13AF
void _SET_STAMINA_VALUE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB910",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_STAMINA_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): FUN_144bdf400 -> ped component FUN_1450dbe50 +0x98 = value; called with -1 * _GET_PED_MAX_STAMINA(player) and with 0 beside SET_PED_PATH_CLIMB_COST_MODIFIER; sorts right after _SET_STAMINA_RECHARGE_MULTIPLIER; which stamina field unknown",
 "scripthook_vi_guess": "SET_SCRIPTED_ANIM_SEAT_OFFSET",
 "scripthook_vi_confidence": "inferred-medium"
}
```

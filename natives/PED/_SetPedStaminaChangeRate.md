---
ns: PED
aliases: ["SET_SCRIPTED_ANIM_SEAT_OFFSET", "_SET_STAMINA_VALUE"]
confidence: rage.tools estimate low
---
## _SET_PED_STAMINA_CHANGE_RATE

```c
// 0xD9020AF1FD9C13AF
void _SET_PED_STAMINA_CHANGE_RATE(Ped p0, float p1);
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
 "estimate": "PED::_SET_PED_STAMINA_CHANGE_RATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdf400 writes the float to +0x98 of the stamina component (the one _GET_PED_STAMINA and CHANGE_PED_STAMINA use). Called with -1*_GET_PED_MAX_STAMINA(player) and with 0 beside SET_PED_PATH_CLIMB_COST_MODIFIER.",
 "scripthook_vi_guess": "SET_SCRIPTED_ANIM_SEAT_OFFSET",
 "scripthook_vi_confidence": "inferred-medium"
}
```

---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_ALL_POLICE_IGNORE_PED

```c
// 0xCC94A82A03884C23
void _SET_ALL_POLICE_IGNORE_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8FFC0",
 "calls": 94,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_ALL_POLICE_IGNORE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_143e96ea0 sets bit 20 of ped law component +0x10; scripts set it with CLEAR_PLAYER_WANTED_LEVEL and clear it with STOP_PED_SPEAKING / SET_PED_CONFIG_FLAG(1062); meaning of the bit unread; between SET_ALL_NEUTRAL_RANDOM_PEDS_FLEE_THIS_FRAME and SET_ALL_RANDOM_PEDS_FLEE_THIS_FRAME (after 0xC163, which fits GTA V SET_ALL_NEUTRAL_RANDOM_PEDS_FLEE)"
}
```

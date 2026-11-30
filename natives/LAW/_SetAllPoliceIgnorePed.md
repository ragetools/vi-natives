---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_ALL_POLICE_IGNORE_PED

```c
// 0xCC94A82A03884C23
void _SET_ALL_POLICE_IGNORE_PED(Ped p0, BOOL p1);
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
 "estimate_evidence": "sets bit 20 of the ped's law component flags (+0x10); scripts set it on the player with CLEAR_PLAYER_WANTED_LEVEL during story beats and clear it at cleanup beside _ENABLE_DISPATCH_LAW_2"
}
```

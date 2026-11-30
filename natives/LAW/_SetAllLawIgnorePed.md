---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_ALL_LAW_IGNORE_PED

```c
// 0x3DB4761858FD0535
void _SET_ALL_LAW_IGNORE_PED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8FE00",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_ALL_LAW_IGNORE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "sets bit 18 of the ped's law component flags (+0x10) to toggle; scripts set it on the player together with 0xCC94 and CLEAR_PLAYER_WANTED_LEVEL; exact effect of the bit unread"
}
```

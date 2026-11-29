---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DISABLE_PED_GROUP_FOLLOW

```c
// 0x519147A7E5AB0182
void _SET_DISABLE_PED_GROUP_FOLLOW(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD65E0",
 "calls": 52,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_DISABLE_PED_GROUP_FOLLOW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): group-member component slot 0x23 (FUN_141155200, the component the group add FUN_144149140 fills) +0x10 bit1 = b; 0x4E6F writes the same bit inverted for every member of a group; scripts set 1 when a ped joins the player's group and 0 when it leaves; what the bit gates is not established"
}
```

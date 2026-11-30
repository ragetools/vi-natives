---
ns: PED
aliases: ["_SET_PED_PROPELLED_FROM_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_RAGDOLL_ON_COLLISION

```c
// 0x12D28EC456982957
void _SET_PED_RAGDOLL_ON_COLLISION(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BDA460",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Ped component 0x49 +0x10 bit 1 = !toggle. Scripts pass 0 right after SET_PED_CAN_RAGDOLL(0)/SET_PED_CAN_RAGDOLL_FROM_PLAYER_IMPACT(0), and 1 on a ped hit by a vehicle; official name and (Ped, BOOL) fit. | blind second reading: SET_PED_RAGDOLL_ON_COLLISION"
}
```

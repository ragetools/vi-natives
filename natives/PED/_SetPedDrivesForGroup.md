---
ns: PED
aliases: ["_SET_PED_DESIRES_GROUP", "_SET_PED_DISABLE_AMBIENT_BEHAVIOUR"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_DRIVES_FOR_GROUP

```c
// 0x9985AF28452D5CEE
void _SET_PED_DRIVES_FOR_GROUP(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BD8BC0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,bool): FUN_144be12d0 writes bit 19 of a ped record flag word, bit 12 of +0xe40 and bit 0 of +0x60 in two components, then re-registers the ped's slot in its group (IS_PED_GROUP_MEMBER/REMOVE_PED_FROM_GROUP callees); scripts set 1 on a driver before TASK_VEHICLE_ESCORT, 0 when done. | third blind reading agrees: _SET_PED_DRIVES_AS_GROUP_ESCORT"
}
```

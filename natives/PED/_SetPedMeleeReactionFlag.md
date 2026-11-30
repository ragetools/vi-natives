---
ns: PED
aliases: ["_SET_PED_MEMORY_FLAG"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_MELEE_REACTION_FLAG

```c
// 0xA57AD1B55EB4E1D8
void _SET_PED_MELEE_REACTION_FLAG(Ped p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Research
```json
{
 "rva": "0x04BD9E10",
 "calls": 214,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Melee component (get-or-create, same as _SET_PED_BRAWLING_STYLE) ORs bit 'flag' into a bitset at +0x628 beside the action-disable sets, dirty bit 8. Scripts set 2 or 12 on hostile peds being set up for fights. | blind second reading: _SET_PED_MELEE_FLAG"
}
```

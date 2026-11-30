---
ns: PED
aliases: ["_SET_PED_MIN_ENGAGE_DISTANCE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_MELEE_TARGET_RANGE

```c
// 0x3C237D14184A9CF6
void _SET_PED_MELEE_TARGET_RANGE(Ped p0, float range);
```

## Parameters
* **p0**:
* **range**:

## Research
```json
{
 "rva": "0x04BD9E90",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Melee component (get-or-create) +0x10d9c = float, dirty bit 0x800. Scripts pass 2.35..15.0 right after REGISTER_TARGET / SET_PED_USING_ACTION_MODE on melee attackers. | blind second reading: _SET_PED_MELEE_LOCK_ON_RANGE"
}
```

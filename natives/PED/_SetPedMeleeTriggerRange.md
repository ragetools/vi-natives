---
ns: PED
aliases: ["_0x49BF8B0B044F142F"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_MELEE_TRIGGER_RANGE

```c
// 0x49BF8B0B044F142F
void _SET_PED_MELEE_TRIGGER_RANGE(Ped p0, float range);
```

## Parameters
* **p0**:
* **range**:

## Research
```json
{
 "rva": "0x04BD9F20",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Melee component (get-or-create) +0xf86c = float, no dirty bit. Scripts pass 5.0 and 2.35 (the latter together with 0x3C23 at the same value) on melee enemies. | blind second reading: _SET_PED_MELEE_MAX_RANGE"
}
```

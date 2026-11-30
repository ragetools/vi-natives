---
ns: PED
aliases: ["_CLEAR_PED_MELEE_ACTION_IF_ACTIVE"]
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_PED_MELEE_ACTION

```c
// 0x759F299DA10575C2
BOOL _CLEAR_PED_MELEE_ACTION(Ped p0, Hash actionHash);
```

## Parameters
* **p0**:
* **actionHash**:

## Return value

## Research
```json
{
 "rva": "0x04BC8010",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, action hash) -> bool: if the ped runs melee task 0x89 whose current action +0x5C0 has hash +0x10 equal to the argument, stops it and returns true; counterpart of _SET_PED_MELEE_ACTION",
 "estimate": "PED::_CLEAR_PED_MELEE_ACTION_IF_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> bool: 144bee5e0: task 0x89 of the ped (141aadbe0) whose action +0x5c0 has hash +0x10 equal to the argument is stopped (144641510) and true returned; scripts pass 0xE13B7E34 in cleanups; sorts after _CLEAR_PED_MELEE_ACTION_DISABLE_FLAGS"
}
```

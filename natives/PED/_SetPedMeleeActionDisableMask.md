---
ns: PED
aliases: ["_SET_PED_MELEE_ACTION_DISABLE_FLAGS"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PED_MELEE_ACTION_DISABLE_MASK

```c
// 0x4370DDF79A0D1F61
void _SET_PED_MELEE_ACTION_DISABLE_MASK(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9BC0",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Folds an int array into a 64-bit mask ORed into melee component +0x610, the set the single-flag native edits; follows it, and ..._FLAGS cannot (FLAG is its prefix and would sort after), so MASK."
}
```

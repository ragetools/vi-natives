---
ns: PED
aliases: ["_SET_PED_TARGET_ACTION_DISABLE_FLAGS"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PED_TARGET_ACTION_DISABLE_MASK

```c
// 0x75691FE93672D757
void _SET_PED_TARGET_ACTION_DISABLE_MASK(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA880",
 "calls": 57,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets/clears one bit per array value in melee component +0x620, the set SET_PED_TARGET_ACTION_DISABLE_FLAG edits; follows that native, where ..._FLAGS cannot sort (FLAG is its prefix), so MASK."
}
```

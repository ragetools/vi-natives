---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_MELEE_ACTION_IF_ACTIVE

```c
// 0x759F299DA10575C2
BOOL _CLEAR_PED_MELEE_ACTION_IF_ACTIVE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC8010",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_CLEAR_PED_MELEE_ACTION_IF_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> bool: 144bee5e0: task 0x89 of the ped (141aadbe0) whose action +0x5c0 has hash +0x10 equal to the argument is stopped (144641510) and true returned; scripts pass 0xE13B7E34 in cleanups; sorts after _CLEAR_PED_MELEE_ACTION_DISABLE_FLAGS"
}
```

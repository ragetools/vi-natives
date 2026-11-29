---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_ALWAYS_TRACKED_PED

```c
// 0xCBB3608EE82081CE
BOOL _ADD_ALWAYS_TRACKED_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C04290",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_ADD_ALWAYS_TRACKED_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool added: 1428e0290 appends the ped pool handle to the global list DAT_147b942c0 (unique); 0xEA9F883BDDE03F25 removes it (1428e0390) and sorts REMOVE_ALL_SHOCKING_EVENTS < x < REMOVE_ATTACHED, so the noun starts AL..AT; 1451ac390 iterates the list as an extra pass of a ped query; noun is a guess"
}
```

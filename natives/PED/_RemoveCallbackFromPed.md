---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_CALLBACK_FROM_PED

```c
// 0x30F42CC01F24E325
void _REMOVE_CALLBACK_FROM_PED(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3EA0",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_CALLBACK_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped, handle -> FUN_141bed850: ped component FUN_144e6ea40 -> FUN_141bed900(handle, kind 4); the handle comes from 0xD0524070845C8EA8(ped, hash, delegate) at 0x4bc61a0 beside the input-action adds, and scripts zero their copy after this call"
}
```

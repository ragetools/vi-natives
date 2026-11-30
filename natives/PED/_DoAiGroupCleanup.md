---
ns: PED
aliases: ["_DELETE_AI_GROUP"]
confidence: rage.tools estimate low
---
## _DO_AI_GROUP_CLEANUP

```c
// 0xEB9443B72FDDEC28
void _DO_AI_GROUP_CLEANUP(Any* p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF3530",
 "calls": 1503,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_DO_AI_GROUP_CLEANUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes &handle of the 0x9E92 object: removes every member, destroys the object and zeroes the handle; scripts call it with 1 in cleanup. Window (DISTANT_COP_CAR_SIRENS..DOES_) forces the DO_ verb."
}
```

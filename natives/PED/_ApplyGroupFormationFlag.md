---
ns: PED
confidence: rage.tools estimate low
---
## _APPLY_GROUP_FORMATION_FLAG

```c
// 0x7CF9727F0F8AE43A
BOOL _APPLY_GROUP_FORMATION_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC68A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_APPLY_GROUP_FORMATION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the ped group (REMOVE_GROUP path); when the formation object +0x1250 passes vfunc +0xE0 stores the bool at +0x12DF and returns true; one call before DOES_GROUP_EXIST"
}
```

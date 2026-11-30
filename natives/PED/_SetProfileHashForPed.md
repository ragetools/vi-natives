---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PROFILE_HASH_FOR_PED

```c
// 0x047A20AA90AD25A6
BOOL _SET_PROFILE_HASH_FOR_PED(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDB2C0",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_SET_PROFILE_HASH_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped component 0x20: validates the hash in a registry (shared with _REQUEST_OUTFIT_NAMED), stores it at +0x314, returns true on success; 0 clears. Called after TASK_CARRIABLE with the carriable's tag hash."
}
```

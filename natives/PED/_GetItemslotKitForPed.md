---
ns: PED
confidence: rage.tools estimate low
---
## _GET_ITEMSLOT_KIT_FOR_PED

```c
// 0x8822848B713C385E
int _GET_ITEMSLOT_KIT_FOR_PED(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E86040",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_ITEMSLOT_KIT_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves ped, appearance component (+0x9c), 143997f50 finds the slot entry whose first int equals the hash among +0x168 groups and returns entry +8; 0 if none."
}
```

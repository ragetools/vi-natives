---
ns: PED
confidence: rage.tools estimate low
---
## _PUSH_PED_MOOD

```c
// 0x5002B783FE5F3AED
void _PUSH_PED_MOOD(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3A00",
 "calls": 470,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_PUSH_PED_MOOD",
 "estimate_confidence": "low",
 "estimate_evidence": "unless 141b13bc0 (shared with _RESET_PED_DRUNKNESS) or already present (1436000d0), pushes the hash on ped comp 144fa1860 stack +0x1640 (count +0x163c, cap +0x1638) and applies its record from DAT_14a9e8908+0x500; 8D79 undoes it"
}
```

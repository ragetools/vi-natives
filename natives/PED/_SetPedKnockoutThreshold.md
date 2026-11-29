---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_KNOCKOUT_THRESHOLD

```c
// 0xEBAC1F71D1A4A2E0
void _SET_PED_KNOCKOUT_THRESHOLD(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9660",
 "calls": 44,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_KNOCKOUT_THRESHOLD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,int<=2000): component 0x15 config (+0x20) +0x120 = int (FUN_141c2b9a0); scripts set 0 beside the incapacitation flag setters; bracket (SET_PED_KEEP_TASK, SET_PED_LASSO_HOGTIE_FLAG); meaning guessed"
}
```

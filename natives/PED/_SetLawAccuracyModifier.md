---
ns: PED
confidence: rage.tools estimate low
---
## _SET_LAW_ACCURACY_MODIFIER

```c
// 0x72E02A6409A77DFF
void _SET_LAW_ACCURACY_MODIFIER(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7310",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_LAW_ACCURACY_MODIFIER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): the handler resolves the ped and does nothing else (a stub in this build); scripts call it right after SET_PED_ACCURACY with 0.3..1.0 or 100; name is the earlier estimate, unverifiable from code"
}
```

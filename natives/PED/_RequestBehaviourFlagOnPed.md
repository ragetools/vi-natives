---
ns: PED
confidence: rage.tools estimate low
---
## _REQUEST_BEHAVIOUR_FLAG_ON_PED

```c
// 0x568CC7DB2DA2B00B
void _REQUEST_BEHAVIOUR_FLAG_ON_PED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2220",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_BEHAVIOUR_FLAG_ON_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f1ee0(ped,bool) -> FUN_1411b96e0(id,5,bool): atomically sets or clears bit 5 of a ped component bitset +0x1550 (clearing +0x1558); native.cs wrappers pass 1 and 0, storyhubs 0"
}
```

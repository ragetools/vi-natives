---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_GLOBAL_FLAG

```c
// 0xA037B6BDB9712179
BOOL _GET_PED_GLOBAL_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCC6A0",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_GLOBAL_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, flag): FUN_140aa6c70 tests the flag in either mask at +0x2f8/+0x2fc of component type 6, else in a static default table 0x147bb7e44; setter 0x1E9DC3DD4AF70C88 (SET_PED_FLEE_ATTRIBUTES..SET_PED_GRAVITY) writes FUN_142964ca0; noun guessed"
}
```

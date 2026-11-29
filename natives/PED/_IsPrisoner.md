---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PRISONER

```c
// 0x65E43BCA5614451F
BOOL _IS_PRISONER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2070",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PRISONER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_142106710(ped ECS id); one call in escapetime next to IS_PED_CUFFED; earlier estimate"
}
```

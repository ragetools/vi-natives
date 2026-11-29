---
ns: PED
confidence: rage.tools estimate low
---
## _IS_SUBDUED

```c
// 0x6048892F1BEB51B4
BOOL _IS_SUBDUED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2290",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_SUBDUED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_14041bb10(ECS id); scripts use it with SET_PED_LASSO_HOGTIE_FLAG and intimidation; earlier estimate"
}
```

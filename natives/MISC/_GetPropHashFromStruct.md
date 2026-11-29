---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_PROP_HASH_FROM_STRUCT

```c
// 0xCFAA3941C99C273E
int _GET_PROP_HASH_FROM_STRUCT(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86FE0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_PROP_HASH_FROM_STRUCT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: pointer to a script struct (&local, &local.f_8, &local.f_10) -> value added to a list; sorts between GET_PROJECTILE_OF_PROJECTILE_TYPE_WITHIN_DISTANCE and GET_RAIN_LEVEL"
}
```

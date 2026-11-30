---
ns: OBJECT
aliases: ["_CACHE_ENTITY_HASH_LIST"]
confidence: rage.tools estimate low
---
## _CALL_OBJECT_ACTION_WITH_PARAMS

```c
// 0x1DAF9AF03C1C9880
void _CALL_OBJECT_ACTION_WITH_PARAMS(Object p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7F410",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_CALL_OBJECT_ACTION_WITH_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "(object, struct): object via ResolveObjectRef with +0x38 non-null, then 144abc1c0 fills local records from the struct; one script calls it in a loop with a struct holding hash 0x789858ED; purpose not established"
}
```

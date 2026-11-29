---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_IS_IN_GROUP

```c
// 0xE5E82BF5CFC982B5
BOOL _TAG_IS_IN_GROUP(int p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467DA0",
 "calls": 117,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_IS_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_144471960 -> FUN_142a1d660(mgr, tag, scope, hash): current script context, then an entry lookup, returns bool; arg2 is the current scope (Method_0(f_1D8)), arg3 a hash (0xFB114EB0, 0x21306F73, 0x1877C1B5); the GROUP wording matches shipped _TAG_RELEASE_GROUP but the lookup was not traced to the list table; unchanged"
}
```

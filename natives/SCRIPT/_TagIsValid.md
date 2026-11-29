---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_IS_VALID

```c
// 0x562C7EF61621054C
BOOL _TAG_IS_VALID(unsigned int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467F80",
 "calls": 979,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_IS_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_144471150: FUN_142a05390 resolves the tag to an entity, FUN_144471370 checks it with FUN_140437210(ent, flags) and, if arg3, FUN_143ce1050; called as (hash, 1024, 0); unchanged"
}
```

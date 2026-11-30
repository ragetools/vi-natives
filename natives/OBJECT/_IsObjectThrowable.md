---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_OBJECT_THROWABLE

```c
// 0x1FC35DBBC3E4B1EF
BOOL _IS_OBJECT_THROWABLE(Object p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD40A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_OBJECT_THROWABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "ResolveObjectRef then 144e8f2f0 tests the object's type mask against constant DAT_1492dfb50; story000 asks it after 0xB462 about an entity of type 3 (object) to classify it; the category word is guessed"
}
```

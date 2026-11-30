---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_PROP_PICKUP

```c
// 0xB462B7D1CCF5FD3E
BOOL _IS_PROP_PICKUP(Object p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD4860",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_PROP_PICKUP",
 "estimate_confidence": "low",
 "estimate_evidence": "ResolveObjectRef then object +0x9c pool handle: component slot 5 present with +0x50 set; story000 asks it then 0x1FC3 about an object entity to decide whether it counts; noun guessed"
}
```

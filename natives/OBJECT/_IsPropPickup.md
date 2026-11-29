---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_PROP_PICKUP

```c
// 0xB462B7D1CCF5FD3E
BOOL _IS_PROP_PICKUP(Entity p0);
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
 "estimate_evidence": "confidence:low: (object) -> bool: CObject resolver, then 144f51b50(+0x9C) = object component 5 present with +0x50 set; paired with 0x1FC3 on a colliding object; word guessed"
}
```

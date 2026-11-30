---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_HELD_ITEM_USES

```c
// 0xD792AE61AEF08048
BOOL _GET_HELD_ITEM_USES(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0AE40",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_HELD_ITEM_USES",
 "estimate_confidence": "low",
 "estimate_evidence": "143c2f660: out = -1, then entity component 1450da490 checked by 14132ff90, out = signed byte +0x528, returns true. moteldrink calls it on a drink item entity and skips it when uses <= 0."
}
```

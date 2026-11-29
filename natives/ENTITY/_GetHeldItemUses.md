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
 "estimate_evidence": "confidence:low: (dynamic entity, &int) -> bool: entity component 0x21 (1450da490) passing 14132ff90, out = signed byte +0x528; moteldrink calls it on an item entity with item tag 0xAD8C93D1 and skips it when the count <= 0, then _SET_ENTITY_CARRYING_FLAG; uses/portions reading of +0x528 is a guess"
}
```

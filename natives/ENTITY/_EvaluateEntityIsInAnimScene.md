---
ns: ENTITY
confidence: rage.tools estimate low
---
## _EVALUATE_ENTITY_IS_IN_ANIM_SCENE

```c
// 0x81BB2A5FADF18311
BOOL _EVALUATE_ENTITY_IS_IN_ANIM_SCENE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C080D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_EVALUATE_ENTITY_IS_IN_ANIM_SCENE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> bool: under lock DAT_14ab43058 copies the 0x40-byte entry list (+0x24/+0x28) of component 144eda390, then true if an entry's handle resolves, lacks flag 0x17, passes 140d860b0 and 1406dd790(handle) is this entity; callers sit beside IS_ENTITY_PLAYING_ANIM_SCENE; model estimate kept"
}
```

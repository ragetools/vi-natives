---
ns: ENTITY
aliases: ["_EVALUATE_ENTITY_IS_IN_ANIM_SCENE"]
confidence: rage.tools estimate low
---
## _ENTITY_IS_IN_ANY_SCRIPTED_SCENE

```c
// 0x81BB2A5FADF18311
BOOL _ENTITY_IS_IN_ANY_SCRIPTED_SCENE(Entity p0);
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
 "estimate": "ENTITY::_ENTITY_IS_IN_ANY_SCRIPTED_SCENE",
 "estimate_confidence": "low",
 "estimate_evidence": "under lock DAT_14ab43058 copies the entity component's (144eda390) 0x40-byte entry list, true if an entry's handle resolves, lacks flag 0x17 and points back at this entity; scripts test it beside IS_ENTITY_PLAYING_ANIM_SCENE"
}
```

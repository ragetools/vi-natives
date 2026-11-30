---
ns: ENTITY
aliases: ["_ENTITY_HAS_TRACKED_RECORD"]
confidence: rage.tools estimate low
---
## _ENTITY_IS_IN_SCRIPTED_SCENE_OF_TYPE

```c
// 0xDFBDBA6EC647BCFA
BOOL _ENTITY_IS_IN_SCRIPTED_SCENE_OF_TYPE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C08130",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_ENTITY_IS_IN_SCRIPTED_SCENE_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "looks the entity handle up in hash map DAT_147661240 and checks record byte +0xc == type and a flag of +0xd; shares the entry-list helpers (140a326b0/140d860b0/1406dd790) only with 81BB; scripts test (ent, 0) before cleanup"
}
```

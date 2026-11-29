---
ns: ENTITY
confidence: rage.tools estimate low
---
## _WORLD_GET_ENTITY_FROM_ID

```c
// 0xB5AD4707FB5E74A2
Entity _WORLD_GET_ENTITY_FROM_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E930E0",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "ENTITY::_WORLD_GET_ENTITY_FROM_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> entity: FUN_1420a02d0 looks the id up in registry DAT_14a922bd8 (FUN_140b44d50, 250 references) and returns the handle of its +0x130 entity (FUN_1402a6520(.., 2)); scripts test DOES_ENTITY_EXIST / IS_ENTITY_A_PED on it with 0xDD3CEDB4 / 0xCB42F8FF ids; word from the model; after 0xE06C, before DEACTIVATE_INTERIOR_ENTITY_SET"
}
```

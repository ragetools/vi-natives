---
ns: ENTITY
aliases: ["_RESET_PHYSICAL_TRANSFORM"]
confidence: rage.tools estimate low
---
## _RESET_ENTITY_PHYSICS

```c
// 0x86172DA55B3ACE36
void _RESET_ENTITY_PHYSICS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505A70",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_RESET_ENTITY_PHYSICS",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity): for entity types 2..4 calls vfunc +0x68 of the +0x38 -> +0x20 object unless flag 8 is set; scripts call it right after SET_ENTITY_COORDS and before FREEZE_ENTITY_POSITION / ATTACH_ENTITY_TO_ENTITY"
}
```

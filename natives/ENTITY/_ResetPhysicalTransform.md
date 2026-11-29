---
ns: ENTITY
confidence: rage.tools estimate low
---
## _RESET_PHYSICAL_TRANSFORM

```c
// 0x86172DA55B3ACE36
void _RESET_PHYSICAL_TRANSFORM(Entity p0);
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
 "estimate": "ENTITY::_RESET_PHYSICAL_TRANSFORM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity CEntity) -> void: FUN_144512fa0, for an entity of type 2..4, calls FUN_140b38590(flags, +0x38 object), which runs vfunc +0x68 of the object unless flag 8 is set; scripts call it right after SET_ENTITY_COORDS or after moving object joints, before FREEZE_ENTITY_POSITION; what is reset is a guess (GTA V RESET_PICKUP_ENTITY_GLOW would sort here but nothing shows glow)"
}
```

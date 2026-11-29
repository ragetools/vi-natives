---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_STYLE

```c
// 0x945ACBE05BE60650
void _SET_ENTITY_INTERACTION_STYLE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C141F0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash): FUN_142ff2c60 -> component 0x22 (queued add when missing) -> FUN_1440cbf00 writes the hash to record +0x8a0; values 0x1857A152 \"blip_style_objective\", 0x21808E98, 0x53EFEE6E, 0xAFAD93F0; a blip style for the entity's prompt; sorts before _SET_ENTITY_INTERACTION_TRIGGER_DISTANCE (4773)"
}
```

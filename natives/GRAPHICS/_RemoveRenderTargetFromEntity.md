---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_RENDER_TARGET_FROM_ENTITY

```c
// 0x6CEAB8DEDA79634D
void _REMOVE_RENDER_TARGET_FROM_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11520",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Under lock 0x147663cc0 finds the entity's 0x80-byte render slot and clears its flags; shared.cs calls it only when HUD._GET_ENTITY_RENDER_TARGET_ID(entity, _GET_RENDERTARGET_HASH_OF_MODEL) != -1, others at bink cleanup.",
 "estimate": "GRAPHICS::_REMOVE_RENDER_TARGET_FROM_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 1419ea370(entity, -1): under lock 0x147663cc0 finds the 0x80-byte slot (0x147662770) of the entity and clears its flags +0x6d; called in cleanup right after releasing bink movies (0x1F33) and before _UNPIN_MAP_ENTITY on the same map entity; noun guessed"
}
```

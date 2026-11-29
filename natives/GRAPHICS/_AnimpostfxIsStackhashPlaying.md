---
ns: GRAPHICS
confidence: rage.tools estimate medium
---
## _ANIMPOSTFX_IS_STACKHASH_PLAYING

```c
// 0x651F95D81107C58A
BOOL _ANIMPOSTFX_IS_STACKHASH_PLAYING(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0D5F0",
 "calls": 294,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_ANIMPOSTFX_IS_STACKHASH_PLAYING",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among HAS_ENTITY_CLEAR_LOS_TO_COORD < HAS_ENTITY_CLEAR_LOS_TO_ENTITY < HAS_ENTITY_COLLIDED_WITH_ANYTHING < HAS_ENTITY_TAG < ANIMPOSTFX_IS_STACKHASH_PLAYING < IS_ENTITY_A_MISSION_ENTITY < IS_ENTITY_A_PED < IS_ENTITY_A_VEHICLE < IS_ENTITY_AN_OBJECT; "
}
```

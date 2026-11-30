---
ns: GRAPHICS
aliases: ["_ANIMPOSTFX_IS_STACKHASH_PLAYING"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_ANIMPOSTFX_STACKHASH_PLAYING

```c
// 0x651F95D81107C58A
BOOL _IS_ANIMPOSTFX_STACKHASH_PLAYING(Hash effect);
```

## Parameters
* **effect**:

## Return value

## Research
```json
{
 "rva": "0x03C0D5F0",
 "calls": 294,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> looks the postfx up in the active list DAT_14ab76268 (1428e0010) and tests it is not finished, as GET_USINGNIGHTVISION does for one fixed hash. Scripts test it before _ANIMPOSTFX_PLAY_TAG / _ANIMPOSTFX_STOP_STACKHASH_POSTFX of the same hash.",
 "estimate": "GRAPHICS::_ANIMPOSTFX_IS_STACKHASH_PLAYING",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among HAS_ENTITY_CLEAR_LOS_TO_COORD < HAS_ENTITY_CLEAR_LOS_TO_ENTITY < HAS_ENTITY_COLLIDED_WITH_ANYTHING < HAS_ENTITY_TAG < ANIMPOSTFX_IS_STACKHASH_PLAYING < IS_ENTITY_A_MISSION_ENTITY < IS_ENTITY_A_PED < IS_ENTITY_A_VEHICLE < IS_ENTITY_AN_OBJECT; "
}
```

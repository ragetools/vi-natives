---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_HIGHLIGHT_FOR_ENTITY

```c
// 0xD770CEF9B796C4AF
void _SET_HIGHLIGHT_FOR_ENTITY(Entity p0, BOOL p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C15440",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_HIGHLIGHT_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL, vector): FUN_143c25010 -> FUN_142ff34b0: FUN_140d0f070(entity, BOOL, 5) picks a ped or non-ped float and applies it with priority 5 (or clears with -1), then the 16-byte vector goes to global 0x146b531e0 (read by FUN_140390af0); always called beside _SET_CARRIABLE_PICKUP_LIGHT with the same BOOL; an outline with a colour is a guess; bracket SET_GLOBAL_BLOCK_CAN_BE_AC"
}
```

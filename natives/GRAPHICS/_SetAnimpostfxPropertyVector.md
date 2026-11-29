---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_ANIMPOSTFX_PROPERTY_VECTOR

```c
// 0x51E810D95B44FFF6
void _SET_ANIMPOSTFX_PROPERTY_VECTOR(int p0, float p1, float p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C125E0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ANIMPOSTFX_PROPERTY_VECTOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (postfx hash, float, float, float) -> FUN_1429115e0 (postfx stack, DAT_14ab76158 lock); arcadegamehunter passes the hash from _ANIMPOSTFX_GET_STACKHASH right after _ANIMPOSTFX_PLAY_TAG; three floats, meaning unknown; must sort after A4D4 (the 146-call postfx strength setter at 0x3c12590) and before E923"
}
```

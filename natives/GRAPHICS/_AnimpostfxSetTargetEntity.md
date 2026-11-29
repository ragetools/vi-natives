---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _ANIMPOSTFX_SET_TARGET_ENTITY

```c
// 0xE2CCA3D98906D13D
void _ANIMPOSTFX_SET_TARGET_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05710",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_ANIMPOSTFX_SET_TARGET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (effect hash 0xACF4945B, entity): 143c37300 -> 142911cd0 (global 14ab76158) with the entity; script calls it right after 0x8D49(same hash, entity coords, intensity); sorts after _ANIMPOSTFX_GET_STACKHASH; subsystem is a guess"
}
```

---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_WORLD_EFFECT_STRENGTH

```c
// 0x5A8659E2BE07757A
void _SET_WORLD_EFFECT_STRENGTH(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C16D20",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_WORLD_EFFECT_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> 14338bfa0: (re)starts a global effect instance of class hash 0xca1d58f8 (140003300), fills its block at 0x1492c7190.. with the float at 0x1492c7248 and flags, then 140bb4750; one call with 1.0; effect unidentified; must sort before START_ENTITY_FIRE"
}
```

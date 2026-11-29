---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_NORMALISED_SCREEN_SIZE_OF_ENTITY

```c
// 0x2B2BAEAC460E8369
BOOL _GET_NORMALISED_SCREEN_SIZE_OF_ENTITY(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0BA90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_NORMALISED_SCREEN_SIZE_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, &vec2) -> bool via 1436aa660 (decompiler halts); the caller takes max(x, y), clamps 0.05..0.5 and rescales, near HUD screen-position and aim-camera natives; sorts after GET_MISSION and before GET_NUMBER_OF_ENTITIES_WITH_TAG"
}
```

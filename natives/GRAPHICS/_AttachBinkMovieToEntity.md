---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _ATTACH_BINK_MOVIE_TO_ENTITY

```c
// 0x9260B80BE1CB2C3A
void _ATTACH_BINK_MOVIE_TO_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05AC0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_ATTACH_BINK_MOVIE_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (movie, entity): 141818b00 walks the entity's drawable list (145162130 +0x2c/+0x30) and sets the movie (140dc57f0) on every target (141818bf0); called from a cleanup/else branch, so it may detach; bracket ..ATTACH_ENTITY_TO_ENTITY_PHYSICALLY"
}
```

---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_SCRIPTED_SAFE_SPHERE

```c
// 0xEC8FD993D6AB21EF
void _REMOVE_SCRIPTED_SAFE_SPHERE(float p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C11590",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_SCRIPTED_SAFE_SPHERE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (x, y, radius) -> 142feb500: removes the matching entry (position and radius within epsilon) from a 5-slot ring of spheres DAT_147f00c90 (count +0xd38); the add is 0xEB4BDA9D2F48B992 (after ADD_OWNED_EXPLOSION, 142feb480); 1401de0d0 tests entity positions against the spheres; one call with radius 30.0; noun guessed"
}
```

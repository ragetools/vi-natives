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
 "estimate_evidence": "(x, y, radius): removes the entry matching within 0.001 from a 5-slot ring of spheres at 0x147f00c90 (count +0xd38) and compacts it; clubscuffle passes a position and 30.0; what the spheres block is unread."
}
```

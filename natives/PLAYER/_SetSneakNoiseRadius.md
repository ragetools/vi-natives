---
ns: PLAYER
aliases: ["_SET_SEARCH_RADIUS_FOR_PLAYER"]
confidence: rage.tools estimate low
---
## _SET_SNEAK_NOISE_RADIUS

```c
// 0x3AF152C8B50EC629
void _SET_SNEAK_NOISE_RADIUS(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508A00",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_SNEAK_NOISE_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "same player-info +0x10c8 object +0x1460 = value; bankheistsetup passes 40.0 next to 0xF876; noun is a guess"
}
```

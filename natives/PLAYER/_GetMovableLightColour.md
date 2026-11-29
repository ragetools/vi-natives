---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MOVABLE_LIGHT_COLOUR

```c
// 0xE8F471CCECC1DDA3
Vector3 _GET_MOVABLE_LIGHT_COLOUR(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045000F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_COLOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> vec4: item +0x78 RGBA bytes /255 (FUN_1445177e0); gamemodes converts it to hue / saturation / value for an editor right after creating an item with 0x11368BCD95E31E73"
}
```

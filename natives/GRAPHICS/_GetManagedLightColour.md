---
ns: GRAPHICS
aliases: ["_GET_MOVABLE_LIGHT_COLOUR"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_MANAGED_LIGHT_COLOUR

```c
// 0xE8F471CCECC1DDA3
Vector3 _GET_MANAGED_LIGHT_COLOUR(int light);
```

## Parameters
* **light**:

## Return value

## Research
```json
{
 "rva": "0x045000F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "FUN_1445177e0: light record +0x78 RGBA bytes each /255 into a vector; gamemodes multiplies the components by 255 for the colour editor right after creating a light",
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_COLOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> vec4: item +0x78 RGBA bytes /255 (FUN_1445177e0); gamemodes converts it to hue / saturation / value for an editor right after creating an item with 0x11368BCD95E31E73"
}
```

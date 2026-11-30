---
ns: GRAPHICS
aliases: ["_DRAW_SPRITE_FROM_HASH_WITH_UV"]
confidence: rage.tools exe-ghidra-consensus
---
## _DRAW_SCRIPT_SPRITE_WITH_UV

```c
// 0x9F47B86CD5A28148
void _DRAW_SCRIPT_SPRITE_WITH_UV(Any dict, int texture, float x, float y, float width, float height, float heading, int red, int green, int blue, int alpha, float u1, float p12, float u2, float p14);
```

## Parameters
* **dict**:
* **texture**:
* **x**:
* **y**:
* **width**:
* **height**:
* **heading**:
* **red**:
* **green**:
* **blue**:
* **alpha**:
* **u1**:
* **p12**:
* **u2**:
* **p14**:

## Research
```json
{
 "rva": "0x03C07B10",
 "calls": 4,
 "arg_cells": 15,
 "return_cells": 0,
 "evidence": "143c2b660 finds the texture by 64-bit dictionary key (map 14ab42f08, as _IS_TEXTURE_IN_DICT) and name hash, then the sprite core 143c34710 (rect, heading, clamped rgba, uv); drawn into entity render targets | blind second reading: _DRAW_SPRITE_ARX_UV"
}
```

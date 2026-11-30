---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-medium
---
## _DRAW_SPRITE_WITH_UV

```c
// 0x8D4DB9B0A2CE7065
void _DRAW_SPRITE_WITH_UV(Any dict, Any texture, float x, float y, float width, float height, float heading, int red, int green, int blue, int alpha, float u1, float p12, float u2, float p14);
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
 "rva": "0x03C07D40",
 "calls": 3,
 "arg_cells": 15,
 "return_cells": 0,
 "evidence": "1444f1730 checks the dictionary, 1444fb010 finds the texture, 143c34710 queues a sprite (centre rect, heading, rgba clamped to 255, uv pair); scripts pass 0.5,0.5,1,1,0,rgba,0,0,1,1 into render targets",
 "estimate": "GRAPHICS::_DRAW_SPRITE_WITH_UV",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (u64 dictionary hash, u64 texture hash, x, y, w, h, heading, r, g, b, a, u1, v1, u2, v2): 1444f1730 checks the dictionary, 1444fb010 finds the texture, 143c34710 draws (same core as 9F47); literal 0x1338F4D77A7A2BE; the plain variant, last of the three"
}
```

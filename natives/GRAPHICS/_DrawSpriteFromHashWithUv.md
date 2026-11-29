---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _DRAW_SPRITE_FROM_HASH_WITH_UV

```c
// 0x9F47B86CD5A28148
void _DRAW_SPRITE_FROM_HASH_WITH_UV(Any p0, int p1, float p2, float p3, float p4, float p5, float p6, int p7, int p8, int p9, int p10, float p11, float p12, float p13, float p14);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:
* **p11**:
* **p12**:
* **p13**:
* **p14**:

## Research
```json
{
 "rva": "0x03C07B10",
 "calls": 4,
 "arg_cells": 15,
 "return_cells": 0,
 "estimate": "GRAPHICS::_DRAW_SPRITE_FROM_HASH_WITH_UV",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (u64 key, int, x, y, w, h, heading, r, g, b, a, u1, v1, u2, v2): 143c2b660 finds the texture by 64-bit key in map DAT_14ab42f08, then 143c34710 draws; scripts pass 0.5,0.5,1,1,0,rgba,0,0,1,1 (a full-screen sprite with UVs); first of three sprite draws in DRAW_LIGHT_WITH_RANGE..ENABLE_ENTITYMASK; variant word from the model estimate"
}
```

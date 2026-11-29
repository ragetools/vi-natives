---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _DRAW_SPRITE_WITH_UV

```c
// 0x8D4DB9B0A2CE7065
void _DRAW_SPRITE_WITH_UV(Any p0, Any p1, float p2, float p3, float p4, float p5, float p6, int p7, int p8, int p9, int p10, float p11, float p12, float p13, float p14);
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
 "rva": "0x03C07D40",
 "calls": 3,
 "arg_cells": 15,
 "return_cells": 0,
 "estimate": "GRAPHICS::_DRAW_SPRITE_WITH_UV",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (u64 dictionary hash, u64 texture hash, x, y, w, h, heading, r, g, b, a, u1, v1, u2, v2): 1444f1730 checks the dictionary, 1444fb010 finds the texture, 143c34710 draws (same core as 9F47); literal 0x1338F4D77A7A2BE; the plain variant, last of the three"
}
```

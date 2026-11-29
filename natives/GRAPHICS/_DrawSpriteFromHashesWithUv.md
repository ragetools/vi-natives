---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _DRAW_SPRITE_FROM_HASHES_WITH_UV

```c
// 0x7EA9CE4910A25596
void _DRAW_SPRITE_FROM_HASHES_WITH_UV(Any p0, Any p1, float p2, float p3, float p4, float p5, float p6, int p7, int p8, int p9, int p10, int p11, float p12, float p13, float p14, float p15);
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
* **p15**:

## Research
```json
{
 "rva": "0x03C07C20",
 "calls": 1,
 "arg_cells": 16,
 "return_cells": 0,
 "estimate": "GRAPHICS::_DRAW_SPRITE_FROM_HASHES_WITH_UV",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 16 cells (two 64-bit texture keys, rect, heading, rgba, UVs, one more int) -> 143c34910 (Ghidra has no function there); same position as the other two sprite draws; one call in 0xA7817A59108476F1 with colours scaled by 255; variant word from the model estimate"
}
```

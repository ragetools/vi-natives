---
ns: GRAPHICS
aliases: ["_DRAW_SPRITE_FROM_HASHES_WITH_UV"]
confidence: rage.tools exe-ghidra-consensus
---
## _DRAW_SPRITE_ARX_WITH_UV

```c
// 0x7EA9CE4910A25596
void _DRAW_SPRITE_ARX_WITH_UV(Any dict, Any texture, float x, float y, float width, float height, float heading, int red, int green, int blue, int alpha, int p11, float u1, float p13, float u2, float p15);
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
* **p11**:
* **u1**:
* **p13**:
* **u2**:
* **p15**:

## Research
```json
{
 "rva": "0x03C07C20",
 "calls": 1,
 "arg_cells": 16,
 "return_cells": 0,
 "evidence": "thunk to the same sprite routine as 8D4D (143c345d0) with one extra int that is not used, as ARX_WITH_UV is DRAW_SPRITE_WITH_UV plus a trailing int in GTA V; 16 cells match; arg order differs | blind second reading: DRAW_SPRITE_ARX_WITH_UV"
}
```

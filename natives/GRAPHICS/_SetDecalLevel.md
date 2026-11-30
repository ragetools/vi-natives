---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_DECAL_LEVEL

```c
// 0xE333698E8BDBB680
void _SET_DECAL_LEVEL(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12C70",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_DECAL_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, float): validates the id handle (FUN_1439dd580), clamps the float to [0,1] and writes it to +0x88 of every 0x290-byte record whose id matches; clubvideo sets 0 then a level, shared sets 1.0 before clearing the id."
}
```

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
 "estimate_evidence": "confidence:low: (id, float): thunk_FUN_1439dd500 checks the id (FUN_1439dd580), clamps the float to [0, const] and writes +0xb5e4 of every 0x290-byte record of DAT_14a21b760 whose +0xb55c is the id; the id comes from 0xD5FD8059A5ADD7F7, which a script fills with position, direction, side vectors and an RGB triple (0.69, 0.52, 0.19) like ADD_DECAL; set to 0, then a progress value, then 1.0; bracket"
}
```

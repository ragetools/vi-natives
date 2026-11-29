---
ns: WATER
confidence: rage.tools estimate low
---
## _SET_GLOBAL_WATER_HEIGHT_OFFSET

```c
// 0x0E6AB09603F21411
void _SET_GLOBAL_WATER_HEIGHT_OFFSET(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8FAF0",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "WATER::_SET_GLOBAL_WATER_HEIGHT_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> global DAT_14a91d744; readers 1455b30d0 / 140b74610 add it to +0x18 (height) of 0x2c-byte entries tested against int16 x/y bounds (water-quad-like table DAT_1492db3b0), 144e5f6d0 broadcasts it in a render pass; treasurehunterplane eases it with a cosine to -7/-10/-3 and back to 0; the water reading is inferred from the entry layout"
}
```

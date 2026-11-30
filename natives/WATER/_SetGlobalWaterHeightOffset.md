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
 "estimate_evidence": "(float) -> stores into global DAT_14a91d744, which readers add to the height (+0x18) of water-quad-like entries; scripts ease the value back to 0 with a cosine lerp each frame (treasurehunterplane); noun guessed from readers"
}
```

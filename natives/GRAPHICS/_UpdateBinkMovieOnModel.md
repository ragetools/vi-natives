---
ns: GRAPHICS
aliases: ["_UPDATE_MODEL_PALETTE_PRESET"]
confidence: rage.tools exe-ghidra-medium
---
## _UPDATE_BINK_MOVIE_ON_MODEL

```c
// 0x8355B9036B837360
BOOL _UPDATE_BINK_MOVIE_ON_MODEL(Hash modelHash, int slot, int binkMovie);
```

## Parameters
* **modelHash**:
* **slot**:
* **binkMovie**:

## Return value

## Research
```json
{
 "rva": "0x03C17F30",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "First arg is a 64-bit model hash (0xE0E79A942FE47901 in a switch over entityModel); converts arg3 via the bink handle table, -1 clears, writes a per-model store (1426175d0); model-wide twin of B385.",
 "estimate": "ENTITY::_UPDATE_MODEL_PALETTE_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit model hash, slot, preset 0..7 or -1) -> 143c21a90: same preset table (140dc57f0), then 1426175d0 -> 14260d750, the per-model store under the same lock 0x147663cc0; scripts apply it to model 0xE0E79A942FE47901 when the entity's model is in a set, beside B385 on the entity"
}
```

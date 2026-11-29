---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _REMOVE_DYNAMIC_DECAL

```c
// 0x10487757FAA18802
void _REMOVE_DYNAMIC_DECAL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10DE0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_REMOVE_DYNAMIC_DECAL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> 143c29cc0: 1435a1670 binary-searches the 0xa0-byte records at DAT_1492aefa0 by id and clears +0x69 and +0x6c (= 0x1ffff, no entity); ids come from 0xD0487A38CFFAC0C9(ground pos, 50, 50, ...) placed with a looped ptfx; removed next to STOP_PARTICLE_FX_LOOPED; noun guessed, bracket REMOVE_DECISION_MAKER_OVERRIDE..REMOVE_ENTITY_*"
}
```

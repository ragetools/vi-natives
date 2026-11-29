---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _BLOCK_FRAGMENT_BREAKING

```c
// 0x0BB4E5BDAF5B995F
void _BLOCK_FRAGMENT_BREAKING(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C05DD0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_BLOCK_FRAGMENT_BREAKING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): 1435d5220 writes global byte 148d3be60; 140d0eaa0 returns !byte & 148d3bdc0, gating a per-frame pass (140d0e8b0); script toggles 1/0 from two task callbacks; bracket _BLOCK_FACTION_FOR_ENTITY.._BLOCK_PICKUP_OBJECT_LIGHT; the pass's purpose is not read, the noun is the earlier estimate"
}
```

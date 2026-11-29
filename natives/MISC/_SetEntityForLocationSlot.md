---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ENTITY_FOR_LOCATION_SLOT

```c
// 0x65F45909812A5248
void _SET_ENTITY_FOR_LOCATION_SLOT(Any p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD72B0",
 "calls": 235,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_ENTITY_FOR_LOCATION_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: {hash,index} + CEntity -> slot [index] (+0x50 stride 0x40) of the 0x149e25070 entry, (script,id) in 0x1492dfad0; bracket SET_ENTITY_COORDS_NO_OFFSET_DEFERRED..SET_FAR_DRAW_VEHICLES; placeholder noun"
}
```

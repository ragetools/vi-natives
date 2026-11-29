---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_ENTITY_MASK_PARAMS

```c
// 0xF710FD0F34B47934
void _SET_ENTITY_MASK_PARAMS(float p0, float p1, float p2, float p3, float p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03C14720",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ENTITY_MASK_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float x5): thunk_FUN_1428ebce0 stores five globals DAT_147b94444..54, nothing else; meditationminigame calls it next to ENABLE_ENTITYMASK and _ADD_ENTITY_TO_ENTITY_MASK_WITH_INTENSITY (0, 0.5); packet unordered, the address neighbours SET_ENTITY_LOD_DIST..SET_ENTITY_MAX_HEALTH admit MASK"
}
```

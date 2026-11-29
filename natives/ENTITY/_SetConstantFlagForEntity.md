---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_CONSTANT_FLAG_FOR_ENTITY

```c
// 0xFA503D9259C7B876
void _SET_CONSTANT_FLAG_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C12B60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_CONSTANT_FLAG_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity): FUN_143c28180 -> dynamic entity (FUN_1407ba630) byte +0xea or 2, never cleared; one call on a vehicle in billionairepenthouse after SET_VEHICLE_STRONG and DECOR_SET_BOOL; meaning of the bit unknown, words only placed to sort after 3178 and before E75D"
}
```

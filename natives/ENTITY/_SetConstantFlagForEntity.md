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
 "estimate_evidence": "(entity): ORs 2 into byte +0xEA of the dynamic entity and never clears it; one call in billionairepenthouse on a vehicle after SET_VEHICLE_STRONG and a decorator. Meaning of the bit unread."
}
```

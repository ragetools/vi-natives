---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_MOD_SLOT_ITEMS

```c
// 0x2E5604C482904422
void _GET_MOD_SLOT_ITEMS(Vehicle p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A845C0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_MOD_SLOT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the vehicle, 143816db0 fills a script array; a shared class method returns the filled array. Noun guessed from the vehicle-mod neighbours."
}
```

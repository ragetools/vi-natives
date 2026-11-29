---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _UNSET_VEHICLE_SCRIPT_SLOT

```c
// 0x3662484A019EC053
void _UNSET_VEHICLE_SCRIPT_SLOT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96AE0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_UNSET_VEHICLE_SCRIPT_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, index) -> 144a98ee0: component 144db7a10 int +0x230 + index*4 = 0; 0x658E (low _UNLOCK_VEHICLE) zeroes all 16 bytes of the same field; introairboat passes 1; meaning of the slots unknown"
}
```

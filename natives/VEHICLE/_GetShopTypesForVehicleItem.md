---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_SHOP_TYPES_FOR_VEHICLE_ITEM

```c
// 0xE9DBC6AEE3CA9477
void _GET_SHOP_TYPES_FOR_VEHICLE_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A85D10",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_SHOP_TYPES_FOR_VEHICLE_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle item, &array) -> 144aaca30: vehicle item table DAT_14a922f20, info +0x10 -> 142a60f90 (+0xb8) 44-bit set, set indices into an array; callers pass _GET_CURRENT_VEHICLE_ITEM and map indices to location types for the nearest-location search; FOR_MOD_ITEM sorts before FOR_VEHICLE_ITEM"
}
```

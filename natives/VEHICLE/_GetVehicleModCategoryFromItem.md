---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MOD_CATEGORY_FROM_ITEM

```c
// 0x40A1B1F0CA052032
int _GET_VEHICLE_MOD_CATEGORY_FROM_ITEM(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86B80",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MOD_CATEGORY_FROM_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mod item) -> int: mod table DAT_14ab83eb8, enabled +0x19, info +0x10 -> +0x18 resolved by 140019da0, -1 when missing; the caller loops over item lists comparing the result; between MARKET_* and MOD_ITEM_SLOT"
}
```

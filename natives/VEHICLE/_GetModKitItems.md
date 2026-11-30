---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_MOD_KIT_ITEMS

```c
// 0x16622DEA083F0D14
BOOL _GET_MOD_KIT_ITEMS(Vehicle p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A84550",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_MOD_KIT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle inventory component 0x1E and vehicle item table DAT_14a922f20 (1409672d0) fill an array and return success; shared returns when false, then reads _GET_CURRENT_VEHICLE_ITEM. Noun guessed."
}
```

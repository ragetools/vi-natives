---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_YEAR_FROM_MODEL

```c
// 0xE88BDD93351703EB
int _GET_VEHICLE_YEAR_FROM_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87560",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_YEAR_FROM_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (model key) -> int: model table DAT_14a922f30 info +0x14; shared shows value/10 in a label with one number and joins it with 8EA4's category label (the decade-and-style reading is a guess); only names after GET_VEHICLE_WINDOW_TINT fit"
}
```

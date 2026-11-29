---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_SERVICE_POST_VEHICLE_ITEMS

```c
// 0x201C89D2F95C87FB
void _STATS_SERVICE_POST_VEHICLE_ITEMS(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464D10",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STATS_SERVICE_POST_VEHICLE_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 14447be50: CVehicle via 140d35050, then 141c33280 walks the vehicle item (DAT_14ab83ec0 table, +0x140 hash) and vehicle inventory component 0x1E (144e68150 +0x304/+0x308) calling 14332fdd0(veh, item), which posts to queue 0x148568a78; one call site in shared"
}
```

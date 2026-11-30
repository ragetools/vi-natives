---
ns: STATS
aliases: ["_STATS_SERVICE_POST_VEHICLE_ITEMS"]
confidence: rage.tools estimate low
---
## _STATSTRACKER_LOG_VEHICLE_ITEMS

```c
// 0x201C89D2F95C87FB
void _STATSTRACKER_LOG_VEHICLE_ITEMS(Any* p0);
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
 "estimate": "STATS::_STATSTRACKER_LOG_VEHICLE_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle) -> ResolveVehicleRef, then 141c33280 walks the vehicle item (+0x140 hash) and vehicle inventory component 0x1E and posts them to the stats module; shared.cs calls it when p4 is 1 or 2"
}
```

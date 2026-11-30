---
ns: STATS
aliases: ["_STATS_SERVICE_POST_VEHICLE_STATE"]
confidence: rage.tools estimate low
---
## _STATSTRACKER_LOG_VEHICLE

```c
// 0x5A5DB0DB968C7379
void _STATSTRACKER_LOG_VEHICLE(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464D70",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STATSTRACKER_LOG_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle) -> ResolveVehicleRef then 143330dd0 posts to the same stats message module as 0x201C; introairboat and robbergetvehicle call it at the end of vehicle stages; payload unknown"
}
```

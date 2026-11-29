---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_SERVICE_POST_VEHICLE_STATE

```c
// 0x5A5DB0DB968C7379
void _STATS_SERVICE_POST_VEHICLE_STATE(Any* p0);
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
 "estimate": "STATS::_STATS_SERVICE_POST_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 14447bdf0: CVehicle via 140d35050 then 143330dd0 (same 0x1433xxxx message module as 0x201C); scripts call it at the end of airboat and getaway-vehicle stages; payload unknown, placeholder"
}
```

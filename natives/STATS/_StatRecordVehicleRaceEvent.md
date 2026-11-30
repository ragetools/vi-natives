---
ns: STATS
aliases: ["_STAT_VEHICLE_RACE_RESULT"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_VEHICLE_RACE_EVENT

```c
// 0xE62D59A309DD7787
void _STAT_RECORD_VEHICLE_RACE_EVENT(Hash p0, int p1, BOOL p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04464740",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_VEHICLE_RACE_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "Reads a vehicle component (0x1E) via 14447bfa0 and posts a stats event; vehicleracing, streetracermeet (0x5D32A699, 0xC85C8052, Method_2()==0, Method_4(), vehicle id), motelmudclub."
}
```

---
ns: AUDIO
aliases: ["_QUEUE_LAW_REPORT_VEHICLE_STREET"]
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_VEHICLE_ON_STREET

```c
// 0x45C3A922203A309E
BOOL _QUEUE_LAW_REPORT_VEHICLE_ON_STREET(Vehicle p0, Ped p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BF78C0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_VEHICLE_ON_STREET",
 "estimate_confidence": "low",
 "estimate_evidence": "144c04f30 builds a vehicle description (14037e810) and a report with the ped and street hash (14246b090) into the report queue; scripts pass the street from GET_STREET_NAME_AT_COORD and PLAYER_PED_ID"
}
```

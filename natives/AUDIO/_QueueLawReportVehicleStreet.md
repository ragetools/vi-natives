---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_VEHICLE_STREET

```c
// 0x45C3A922203A309E
BOOL _QUEUE_LAW_REPORT_VEHICLE_STREET(Entity p0, Entity p1, int p2);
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
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_VEHICLE_STREET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, ped, street hash) -> bool: the vehicle description of 3020 plus the street from GET_STREET_NAME_AT_COORD (144c04f30) -> 140365c60"
}
```

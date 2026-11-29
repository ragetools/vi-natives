---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_STOLEN_VEHICLE

```c
// 0x3020D780C1CFFDD7
BOOL _QUEUE_LAW_REPORT_STOLEN_VEHICLE(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF7830",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_STOLEN_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, ped) -> bool: vehicle (140d35050) description (14037d980/14037e810) plus ped -> 142466d50 report -> 140365c60; called with the vehicle the ped uses, in a crime-type switch"
}
```

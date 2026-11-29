---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_INDICATOR_ON

```c
// 0x72108D977846C5D0
BOOL _IS_VEHICLE_INDICATOR_ON(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8A280",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_INDICATOR_ON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> lights/siren component 0x1C (144e9dbe0), light slot looked up by hash 0xE91D4563 (bool) or 0xF9C8D7FC (14006bd00/14006bee0, index <= 0x3f) and tested by 144ec39f0; the two hashes are unresolved, so which lights is a guess; IS_VEHICLE_IN_BURNOUT..IS_VEHICLE_MODEL"
}
```

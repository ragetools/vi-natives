---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_TRAIN_STATIONARY

```c
// 0x1440C81C22EFF31E
void _SET_TRAIN_STATIONARY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91730",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_TRAIN_STATIONARY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9fa40: vehicle types 12..14 (trains) only, train component 140830a60 +0x10 bit 9 = bool; every caller clears it (0) on a stored train during cleanup next to 0x9946; bracket SET_TRAIN_SPEED.._SET_TRAIN_STOPS_FOR_STATIONS; bit meaning not read"
}
```

---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_VEHICLE_DRIVER_FLAG

```c
// 0xD5DF19643D726C73
void _SET_SCRIPTED_VEHICLE_DRIVER_FLAG(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A912D0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_SCRIPTED_VEHICLE_DRIVER_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool): driver/transport flags component 0x30011 (144e24670) +0x10 bit 3 stored inverted, notify 3; proofing helper passes !invincible, race setups pass 0 beside SET_VEHICLE_IS_RACING"
}
```

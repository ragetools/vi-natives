---
ns: VEHICLE
aliases: ["_SET_VEHICLE_SMOOTH_STOP"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SMOOTH_STEERING

```c
// 0x8604DA1A956F997C
void _SET_VEHICLE_SMOOTH_STEERING(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94720",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_SMOOTH_STEERING",
 "estimate_confidence": "low",
 "estimate_evidence": "Driver-AI component (index 0x11) flags +0x14 bit 28 with notify 0x3c; set 1 on chase/race vehicles with SET_VEHICLE_IS_RACING, SET_DISABLE_SUPERDUMMY, max speed; noun guessed"
}
```

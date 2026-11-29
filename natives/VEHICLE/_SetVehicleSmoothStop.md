---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SMOOTH_STOP

```c
// 0x8604DA1A956F997C
void _SET_VEHICLE_SMOOTH_STOP(Entity p0, BOOL p1);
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
 "estimate": "VEHICLE::_SET_VEHICLE_SMOOTH_STOP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> driver AI component 0x30011 bitset +0x14 bit 28, notified 0x3c; set with SET_DISABLE_SUPERDUMMY and load-collision on chase vehicles; sorts after 0x93B1 and before 0x1B91, 0x3DF5, 0x422C, STAYS_FROZEN; meaning of the bit not read"
}
```

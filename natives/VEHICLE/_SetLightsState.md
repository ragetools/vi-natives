---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LIGHTS_STATE

```c
// 0x322DBCF7D628E999
void _SET_LIGHTS_STATE(Vehicle p0, int p1, BOOL p2, int p3, int p4);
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
 "rva": "0x04A90310",
 "calls": 132,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LIGHTS_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, hash, bool, mode<=2, time) -> 144aa1570(..., explicit=1): lights component 0x1c applies the given on/off to the named light via 1419b8e40 (SET_VEHICLE_LIGHTS path); scripts pass light hashes with 1/0"
}
```

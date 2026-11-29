---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_VEHICLE_DRIVER_FLAG

```c
// 0xD5DF19643D726C73
void _SET_SCRIPTED_VEHICLE_DRIVER_FLAG(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144aa00d0: driver AI component 0x30011 (144e24670) +0x10 bit 3 stored inverted (bit set when false), notify 3; scripts pass !invincible in a vehicle-proofing helper beside SET_TRANSPORT_CONFIG_FLAG/0xB45E, and (p1==0) beside SET_VEHICLE_IS_RACING; must sort between 0x587D and 0x9E75"
}
```

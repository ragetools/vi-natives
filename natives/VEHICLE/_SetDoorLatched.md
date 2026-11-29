---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_DOOR_LATCHED

```c
// 0x93B934401587D3FF
void _SET_DOOR_LATCHED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8F160",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_DOOR_LATCHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, door, bool) -> component 144f1bf10, door entry 14099b8c0(index) +0x58 bit 20 = bool; scripts set doors 4 and 5 (bonnet, boot) to 1 on mission vehicles beside SET_VEHICLE_CAN_BE_TARGETTED(0); after SET_DOOR_ALLOWED_TO_BE_BROKEN_OFF (the vehicle-door family); what the bit blocks is a guess"
}
```

---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _SET_DOOR_LATCHED

```c
// 0x93B934401587D3FF
void _SET_DOOR_LATCHED(Vehicle p0, int doorIndex, BOOL toggle);
```

## Parameters
* **p0**:
* **doorIndex**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A8F160",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(vehicle,door,bool): door entry from the vehicle door component (SET_DOOR_ALLOWED_TO_BE_BROKEN_OFF-shared lookup) +0x58 bit 20 = bool; scripts set doors 4 and 5 (bonnet, boot) to 1 on mission vehicles.",
 "estimate": "VEHICLE::_SET_DOOR_LATCHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, door, bool) -> component 144f1bf10, door entry 14099b8c0(index) +0x58 bit 20 = bool; scripts set doors 4 and 5 (bonnet, boot) to 1 on mission vehicles beside SET_VEHICLE_CAN_BE_TARGETTED(0); after SET_DOOR_ALLOWED_TO_BE_BROKEN_OFF (the vehicle-door family); what the bit blocks is a guess"
}
```

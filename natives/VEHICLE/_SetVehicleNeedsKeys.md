---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_NEEDS_KEYS

```c
// 0xE0EF4FFB6A7C23C7
void _SET_VEHICLE_NEEDS_KEYS(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A93EA0",
 "calls": 65,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_NEEDS_KEYS",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle access component (index 0x12) flags +0x10 bit 13 with notify 0xd; set 1 beside SET_VEHICLE_ALARM and SET_VEHICLE_DOORS_LOCKED(5), 0 when handing the vehicle to the player; sibling of 0xEF71 (bit 12)"
}
```

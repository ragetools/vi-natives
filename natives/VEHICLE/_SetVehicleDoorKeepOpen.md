---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DOOR_KEEP_OPEN

```c
// 0x148D253A58F70D6A
void _SET_VEHICLE_DOOR_KEEP_OPEN(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A92CE0",
 "calls": 31,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DOOR_KEEP_OPEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, door, bool) -> door component 0xf (144f1bf10) entry with id +0x60 == door (stride 0xc0), skipped if broken (+8 -> +0x18 bit0) or +0x58 bit 0x40000, 14380c8f0 sets +0x5c bit4; used beside SET_VEHICLE_DOOR_OPEN; bracket SET_VEHICLE_DOOR_CONTROL..SET_VEHICLE_DOOR_LATCHED"
}
```

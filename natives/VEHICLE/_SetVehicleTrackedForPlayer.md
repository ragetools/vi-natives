---
ns: VEHICLE
aliases: ["_SET_VEHICLE_THEFT_ALLOWED"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VEHICLE_TRACKED_FOR_PLAYER

```c
// 0x965BAB901B3D392E
void _SET_VEHICLE_TRACKED_FOR_PLAYER(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A94AF0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets a bool in the towing/attachment component (+0x121 bit 6) and the boat-anchor component (+0x1c1), falling back to pending global slots when absent; scripts set 1 on the player's vehicle and 0 beside _CLEAR_ALL_SEAT_PREFERENCE_SLOTS. | blind second reading: _SET_VEHICLE_TRACKED"
}
```

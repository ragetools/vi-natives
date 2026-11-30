---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _SET_HELI_WAYPOINT_SPEED_MULTIPLIER

```c
// 0x004EEA922F2370BD
void _SET_HELI_WAYPOINT_SPEED_MULTIPLIER(Vehicle p0, float multiplier);
```

## Parameters
* **p0**:
* **multiplier**:

## Research
```json
{
 "rva": "0x044C3330",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Heli/blimp: heli task 0x1ff +0x5f4 = clamped value (the field 0x54D9 clamps to 1..10); scripts pass 1.0/3.0 beside 0x1003 and the steer/roll bias setters | blind second reading: _SET_HELI_FLIGHT_SPEED_MULTIPLIER"
}
```

---
ns: VEHICLE
aliases: ["_OVERRIDE_VEHICLE_AUDIO_VARIATION"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _OVERRIDE_VEHICLE_SEAT_RESERVATION

```c
// 0x6508903FCB3FEE66
void _OVERRIDE_VEHICLE_SEAT_RESERVATION(Vehicle p0, int seat_index);
```

## Parameters
* **p0**:
* **seat_index**:

## Research
```json
{
 "rva": "0x04BF7050",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Requires a ped-in-vehicle state, bounds-checks the seat index against the seat array and queues an update; scripts call it with 0 next to config flag 54 and SET_VEHICLE_IS_WANTED. | third blind reading agrees: _OVERRIDE_VEHICLE_SEAT_STATE"
}
```

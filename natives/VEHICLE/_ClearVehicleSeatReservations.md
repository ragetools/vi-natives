---
ns: VEHICLE
aliases: ["_CLEAR_VEHICLE_AUDIO_OVERRIDE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_VEHICLE_SEAT_RESERVATIONS

```c
// 0x114F718A70422197
void _CLEAR_VEHICLE_SEAT_RESERVATIONS(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF2AA0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Vehicle only; both callers run it on cleanup after the transport seat preference reset and before _CLEAR_VEHICLE_TASKS. Callees touch vehicle passenger and transport-occupied checks. | third blind reading agrees: _CLEAR_VEHICLE_SEAT_RESERVATIONS"
}
```

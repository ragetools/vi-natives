---
ns: VEHICLE
aliases: ["_SET_VEHICLE_MUD_LEVEL"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_MUD_LEVEL_FOR_VEHICLE

```c
// 0x9B34CD75B2EA1B68
void _SET_MUD_LEVEL_FOR_VEHICLE(Vehicle p0, float level);
```

## Parameters
* **p0**:
* **level**:

## Research
```json
{
 "rva": "0x04A906D0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float 0..1) -> dirt component 144ec8c40, 14506fea0(comp, value, 0, 1, 0) the mud layer _RESET_ALL_VEHICLE_DIRT clears; scripts set it beside SET_VEHICLE_DIRT_LEVEL / _SET_VEHICLE_WET_LEVEL (dump calls it _SET_VEHICLE_MUD_LEVEL, which sorts outside)",
 "estimate": "VEHICLE::_SET_MUD_LEVEL_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float 0..1) -> dirt component 144ec8c40, 14506fea0(comp, value, 0, 1, 0), the layer 0x64F3 zeroes; the decompiled shared.cs prints it as _SET_VEHICLE_MUD_LEVEL (old estimate) beside SET_VEHICLE_DIRT_LEVEL; bracket SET_MISSION_TRAIN_COORDS..0x9399 forces SET_M[I-Z]../SET_N/O; layer word is the estimate"
}
```

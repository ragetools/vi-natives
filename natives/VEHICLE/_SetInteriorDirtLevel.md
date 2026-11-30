---
ns: VEHICLE
aliases: ["_SET_INTERIOR_MUD_LEVEL"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_INTERIOR_DIRT_LEVEL

```c
// 0x5575CDEB38C8B5A0
void _SET_INTERIOR_DIRT_LEVEL(Vehicle p0, float level);
```

## Parameters
* **p0**:
* **level**:

## Research
```json
{
 "rva": "0x04A90070",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float 0..1) -> dirt component, SetVehicleDirtLevel helper with layer 2 (SET_VEHICLE_DIRT_LEVEL uses layer 0); story script sets 0.4 when _GET_INTERIOR_DIRT_LEVEL < 0.4; shared.cs zeroes it with dirt and mud",
 "estimate": "VEHICLE::_SET_INTERIOR_MUD_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float 0..1) -> dirt component 144ec8c40, 140967b90 layer 2 (SET_VEHICLE_DIRT_LEVEL writes layer 0); 0x64F3 zeroes this layer; shared.cs sets it to 0 with dirt and 0x9B34; layer meaning is the model's estimate"
}
```

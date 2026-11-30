---
ns: VEHICLE
aliases: ["_SET_LIGHTS_STATE_BY_INDEX"]
confidence: rage.tools estimate low
---
## _SET_LIGHTS_TO_CONTROL_INPUT_STATE

```c
// 0xE4DD7ADCA161102B
void _SET_LIGHTS_TO_CONTROL_INPUT_STATE(Vehicle p0, int p1, BOOL p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A90380",
 "calls": 5,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LIGHTS_TO_CONTROL_INPUT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "twin of 0x322D with explicit=0: state comes from the vehicle control input for the hash (SharedBy12_SetVehicleControlInputInt) instead of the bool; scripts call it after 0x7DA1(veh, hash, 0, 0)"
}
```

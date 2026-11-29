---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LIGHTS_STATE_BY_INDEX

```c
// 0xE4DD7ADCA161102B
void _SET_LIGHTS_STATE_BY_INDEX(Entity p0, int p1, BOOL p2, int p3, int p4);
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
 "estimate": "VEHICLE::_SET_LIGHTS_STATE_BY_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, index, bool, mode <= 2, time) -> 144aa1570: lights component 0x1c (144e9dbe0) per-index state with clip playback (1419b8e40, 14006bd00), the component of _SET_HEADLIGHT_STATE / _SET_EMERGENCY_LIGHTS_STATE; scripts reset (veh, idx, 0, 0, 0) after SET_VEHICLE_LIGHTS(0)"
}
```

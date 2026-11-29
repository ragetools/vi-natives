---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_EMERGENCY_LIGHTS_STATE

```c
// 0x23E82748BCEE97B8
void _SET_EMERGENCY_LIGHTS_STATE(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A8F360",
 "calls": 15,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_EMERGENCY_LIGHTS_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, state<=5, mode<3, time) -> vehicle component 0x1c (144e9dbe0), 1419b8100 stores state in +0x60 bits 3..5 and plays the per-state hash from table 1465462b0 (state 1 fallback 0x4033cb99) via 14006c4f0; scripts call it beside SET_VEHICLE_ENGINE_ON / SET_VEHICLE_LIGHTS / SET_VEHICLE_HAS_MUTED_SIRENS on police and service vehicles, (4,2,2000) on wanted cars; sibling 0x4F5D183C"
}
```

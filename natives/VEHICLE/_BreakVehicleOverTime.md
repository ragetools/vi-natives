---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _BREAK_VEHICLE_OVER_TIME

```c
// 0x12F6388599A76A09
void _BREAK_VEHICLE_OVER_TIME(Entity p0, Entity p1, float p2, int p3, BOOL p4, BOOL p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x04A7F240",
 "calls": 7,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "VEHICLE::_BREAK_VEHICLE_OVER_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, ped, float, int ms, int, bool, int ms): vehicle damage component 144db7a10 and the ped (culprit) go to 143d55610 with the first ms * 0.001 as seconds and the second int required <= the first; callers pass (0.5, 10, 0, 0, 0) and (5.0, 5000, 0, 1, 3000); between BLIP_SIREN and _BRING_VEHICLE_TO_HALT_MS; what is damaged is unknown"
}
```

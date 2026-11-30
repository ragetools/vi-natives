---
ns: VEHICLE
aliases: ["_BREAK_VEHICLE_OVER_TIME"]
confidence: rage.tools exe-ghidra-medium
---
## _BRING_VEHICLE_TO_HALT_FOR_PED

```c
// 0x12F6388599A76A09
void _BRING_VEHICLE_TO_HALT_FOR_PED(Vehicle p0, Ped p1, float distance, int durationMs, BOOL p4, BOOL p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **distance**:
* **durationMs**:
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
 "evidence": "(vehicle, ped, float, ms, bool, bool, int): validates ms vs the last int, then 143d55610 (shared only with BRING_VEHICLE_TO_HALT and _MS) on component 144db7a10 with ms*0.001 and the ped; scripts halt the player's vehicle in a volume (5.0, 1000)",
 "estimate": "VEHICLE::_BREAK_VEHICLE_OVER_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, ped, float, int ms, int, bool, int ms): vehicle damage component 144db7a10 and the ped (culprit) go to 143d55610 with the first ms * 0.001 as seconds and the second int required <= the first; callers pass (0.5, 10, 0, 0, 0) and (5.0, 5000, 0, 1, 3000); between BLIP_SIREN and _BRING_VEHICLE_TO_HALT_MS; what is damaged is unknown"
}
```

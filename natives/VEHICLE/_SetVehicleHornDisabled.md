---
ns: VEHICLE
aliases: ["_SET_VEHICLE_HEADLIGHTS_DISABLED"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_HORN_DISABLED

```c
// 0x815106AA134B48C1
void _SET_VEHICLE_HORN_DISABLED(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A937E0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_HORN_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Lights/siren component byte +0x61 bit 3 = bool; scripts set 1 with SET_VEHICLE_HAS_MUTED_SIRENS, SET_VEHICLE_LIGHTS and deformation scale; noun guessed"
}
```

---
ns: VEHICLE
aliases: ["_SET_VEHICLE_DENT_RESISTANT"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DETONATION_MODE

```c
// 0x0EF09C0BCE05C4AD
void _SET_VEHICLE_DETONATION_MODE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A929E0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DETONATION_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "Damage component 0x1: sets bytes +0x298/+0x279/+0x281/+0x282 = bool, deformation scale +0x284 = global or 1.0, updates explode component; scripts set it with tyres-can-burst/wheels-can-break and !toggle to 0xDD0F"
}
```

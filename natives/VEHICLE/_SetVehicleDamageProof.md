---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DAMAGE_PROOF

```c
// 0xF1A556FF345A1F7A
void _SET_VEHICLE_DAMAGE_PROOF(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92750",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DAMAGE_PROOF",
 "estimate_confidence": "low",
 "estimate_evidence": "Damage component 0x1 settings struct, byte +0x279 = bool, applied via the SET_VEHICLE_DAMAGE_SCALES setter; always called right after 0x09BC on armoured-truck vehicles"
}
```

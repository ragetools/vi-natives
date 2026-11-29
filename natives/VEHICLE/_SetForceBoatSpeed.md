---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_FORCE_BOAT_SPEED

```c
// 0xE01AA75E6EB59490
void _SET_FORCE_BOAT_SPEED(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F730",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_FORCE_BOAT_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> component 1416934b0, 14380e140 stores +0x444 and sets dirty bit 0x20 of +0x4a0; introboatchase passes 0 after 0x0FD5071A3B9FCF98 on the chase boat; between _SET_FLASHLIGHT_ON_WEAPON_OBJECT and SET_FORCE_HD_VEHICLE; the model's estimate"
}
```

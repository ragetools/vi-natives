---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DAMAGE_ENABLED

```c
// 0x09BC1070B32D8BD9
void _SET_VEHICLE_DAMAGE_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A926F0",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DAMAGE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x1 (144db7a10) struct +0x278..+0x298: byte +0x278 = bool, applied by 140fb00b0; every caller passes !invincible right after SET_ENTITY_INVINCIBLE; 0x900563B76B45FEF7 writes the float +0x284 of the same struct; sorts before SET_VEHICLE_DAMAGE_SCALES"
}
```

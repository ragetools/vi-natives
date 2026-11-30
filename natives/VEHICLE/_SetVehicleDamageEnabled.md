---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DAMAGE_ENABLED

```c
// 0x09BC1070B32D8BD9
void _SET_VEHICLE_DAMAGE_ENABLED(Vehicle p0, BOOL p1);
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
 "estimate_evidence": "Damage component 0x1 settings struct +0x278..+0x298 copied, byte +0x278 = bool, applied through the SET_VEHICLE_DAMAGE_SCALES setter; scripts pass !invincible right after SET_ENTITY_INVINCIBLE"
}
```

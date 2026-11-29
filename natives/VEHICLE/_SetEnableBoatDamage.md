---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_ENABLE_BOAT_DAMAGE

```c
// 0xFA465116B7A4FA10
void _SET_ENABLE_BOAT_DAMAGE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F3C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_ENABLE_BOAT_DAMAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> boat component 144f80af0 +0x669 bit 0 = !bool; coastguardcargoship calls it with 1 among damage settings (SET_VEHICLE_EXPLODES_ON_HIGH_EXPLOSION_DAMAGE); between 0x23E8 (_SET_EMERGENCY_LIGHTS_STATE) and SET_ENABLE_VEHICLE_SLIPSTREAMING; meaning guessed"
}
```

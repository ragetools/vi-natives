---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_SHOT_DAMAGE

```c
// 0x5301BE5AE8740118
void _DISABLE_VEHICLE_SHOT_DAMAGE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A809F0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_SHOT_DAMAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets bit 5 of +0x224 of vehicle component 144db7a10 from the bool; scripts set it to 1 on armoured trucks and robbery/ambulance vehicles beside SET_VEHICLE_ENGINE_ON and tyre part parameters. Noun guessed."
}
```

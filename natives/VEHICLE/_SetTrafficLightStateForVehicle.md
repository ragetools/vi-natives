---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_TRAFFIC_LIGHT_STATE_FOR_VEHICLE

```c
// 0x79C3A6DD968D5E7B
void _SET_TRAFFIC_LIGHT_STATE_FOR_VEHICLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91550",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_TRAFFIC_LIGHT_STATE_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9fc50: vehicle type +0xfa <= 6 only, lights/siren component 0x1c (144e9dbe0), 14006be10(comp, descriptor 1466cea00, mode 4, bool) (the descriptor setter 0x3309 uses); callers planesmuggling/billionairefun with GET_PLAYER_WANTED_LEVEL, ARE_WITNESSES_ACTIVE; which state the descriptor is not resolved"
}
```

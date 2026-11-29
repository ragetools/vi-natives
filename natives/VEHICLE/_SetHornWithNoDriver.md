---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_HORN_WITH_NO_DRIVER

```c
// 0xFED1D54B28B0B6C3
void _SET_HORN_WITH_NO_DRIVER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8FD20",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_HORN_WITH_NO_DRIVER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x3000A (get-or-add 141991b20, 144dc4490) byte +0x3e27 = bool; coppatdown calls it with 1 right after AUDIO.SET_SIREN_WITH_NO_DRIVER(veh, 1); bracket SET_HELI_RESIST_TO_EXPLOSION..; meaning guessed"
}
```

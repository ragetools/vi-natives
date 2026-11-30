---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_HORN_WITH_NO_DRIVER

```c
// 0xFED1D54B28B0B6C3
void _SET_HORN_WITH_NO_DRIVER(Vehicle p0, BOOL p1);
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
 "estimate_evidence": "(vehicle, bool) -> get-or-add audio component 0x3000a (141991b20) byte +0x3e27 = bool; coppatdown calls it with 1 right after AUDIO.SET_SIREN_WITH_NO_DRIVER(veh, 1)"
}
```

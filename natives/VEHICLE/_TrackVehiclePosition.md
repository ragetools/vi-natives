---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TRACK_VEHICLE_POSITION

```c
// 0xB48B18AC6B115480
void _TRACK_VEHICLE_POSITION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96270",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRACK_VEHICLE_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> FUN_143d4ce50 on component FUN_144db7a10: bit 1 of +0x224; turning it on stores a transform at +0x510 (FUN_144e40a00) and registers with a global list; scripts move it from the previous to the current player vehicle; bracket after 0x8C3B, before 0xDC8C; meaning guessed"
}
```

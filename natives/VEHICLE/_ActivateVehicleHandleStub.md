---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ACTIVATE_VEHICLE_HANDLE_STUB

```c
// 0x8800EF23D36DDD49
void _ACTIVATE_VEHICLE_HANDLE_STUB(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7E270",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_ACTIVATE_VEHICLE_HANDLE_STUB",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle): empty handler, takes the lock and returns; gamemodes calls it with 0xE375 on two handles of an object being torn down (+0x20, +0x18); after _ACTIVATE_VEHICLE_FLAG_OVERRIDE; nothing to name it by"
}
```

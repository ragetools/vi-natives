---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_REGISTERED_VEHICLE_HASH

```c
// 0x30781299D6C7DCAA
int _GET_REGISTERED_VEHICLE_HASH(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A85680",
 "calls": 46,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_REGISTERED_VEHICLE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, bool -> component 144db6340 +0x140 (a hash); with false returns 0 when component 0x1E +0x4e9 bit 2 is set; scripts compare it to fixed hashes (0x6B11A4EE, 0x67E31A2B, 0xB2EAC9EF) and store it in an int decorator; noun is a guess"
}
```

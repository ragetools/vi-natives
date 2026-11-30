---
ns: VEHICLE
aliases: ["_GET_REGISTERED_VEHICLE_HASH"]
confidence: rage.tools estimate low
---
## _GET_PREDEFINED_VEHICLE_HASH

```c
// 0x30781299D6C7DCAA
int _GET_PREDEFINED_VEHICLE_HASH(Vehicle p0, BOOL p1);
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
 "estimate": "VEHICLE::_GET_PREDEFINED_VEHICLE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "CVehicle component 144db6340 hash at +0x140; with false returns 0 when inventory component +0x4e9 bit 2 is set; scripts compare it to fixed hashes or fall back from DECOR_GET_INT; noun guessed"
}
```

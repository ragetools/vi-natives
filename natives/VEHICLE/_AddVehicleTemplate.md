---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ADD_VEHICLE_TEMPLATE

```c
// 0xB06B500DCD937238
unsigned int _ADD_VEHICLE_TEMPLATE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A7E690",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_ADD_VEHICLE_TEMPLATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle CVehicle, bool) -> u32: FUN_14594b040 allocates a 0xE0-byte record (FUN_141a36c70), fills it from the vehicle with mask 0xffffffff (bool set, when FUN_14586bc00() <= 0x31) or 0xffffff03, gives it a unique random id (0x5cdcfaa7 generator, checked by FUN_14594b130), appends it to DAT_14a4b9c30 and returns the id; scripts cache it per vehicle; sorts ADD_VEHICLE_STUCK_CHECK_WI"
}
```

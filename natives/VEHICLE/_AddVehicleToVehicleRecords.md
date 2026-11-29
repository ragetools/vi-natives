---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ADD_VEHICLE_TO_VEHICLE_RECORDS

```c
// 0x7C4A420DE0927E91
unsigned int _ADD_VEHICLE_TO_VEHICLE_RECORDS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7E700",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_ADD_VEHICLE_TO_VEHICLE_RECORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> id: unless 1450e6b20(veh, DAT_14ab56e38) or driver flag +0x19 bit 5, 14594b040(veh, 0x1ffffffff) allocates a 0xe0-byte record (141c729d0 copies vehicle state incl. the 0x1E inventory component) with a hashed id and appends it to DAT_14a4b9c30; 0xB06B500DCD937238 just before it uses the same creator with other flags; sorts STUCK_CHECK_WITH_WARP < x < UPSIDEDOWN_CHECK"
}
```

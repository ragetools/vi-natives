---
ns: PED
aliases: ["_ADD_VEHICLE_SPEECH_FOR_PED"]
confidence: rage.tools estimate low
---
## _ADD_VEHICLE_ENTRY_REQUEST_FOR_PED

```c
// 0x8E9AFE80626AEE27
BOOL _ADD_VEHICLE_ENTRY_REQUEST_FOR_PED(Entity p0, Hash p1, Entity p2, int p3, int p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x04BF10B0",
 "calls": 26,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "PED::_ADD_VEHICLE_ENTRY_REQUEST_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves ped and vehicle, gets (or adds, id 10) a ped component, returns false if the hash is already in its list (FUN_1437e13a0), else adds (hash, vehicle, flags, seat+1, p5) via FUN_1437e11d0; scripts pass (ped,0x62F33665,veh,-1/0,16,0); noun is a guess"
}
```

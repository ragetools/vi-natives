---
ns: VEHICLE
confidence: rage.tools exe-behaviour
---
## _DOES_VEHICLE_HAVE_ALL_TAGS

```c
// 0x3FAFC54A40461B2E
BOOL _DOES_VEHICLE_HAVE_ALL_TAGS(Vehicle p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A80DB0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(vehicle, int[] tags) -> bool: 145a30550 copies the script array, then 141cd61a0 tests each hash against the vehicle tag set at +0x680 of component 144db6340 and returns false on the first missing one; the next handler 0x1A15286F2D390FFA is the any-of test (14213d4d0 returns on the first hit), mirroring 0x59FF (ALL) < _DOES_VEHICLE_MODEL_HAVE_ANY_TAG; scripts pass {0xCD9A9A65} and {0xD21F1E31,0x79"
}
```

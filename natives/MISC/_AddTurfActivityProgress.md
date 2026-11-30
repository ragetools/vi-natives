---
ns: MISC
confidence: rage.tools estimate low
---
## _ADD_TURF_ACTIVITY_PROGRESS

```c
// 0x2193BF6A96393F03
void _ADD_TURF_ACTIVITY_PROGRESS(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C050A0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_ADD_TURF_ACTIVITY_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound hash, activity hash, delta): adds delta to the activity's count in the compound runtime map, clamps it to the definition's max (+0x10) and posts progress/complete events (types 2 and 3). Scripts call it right after 0x5817 with the same pair."
}
```

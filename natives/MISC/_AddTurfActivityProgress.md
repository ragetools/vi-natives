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
 "estimate_evidence": "confidence:low: (compound hash, activity hash, delta): 142afbba0 adds delta to the activity count (142afa460) clamped to its max (+0x10 of the compound definition entry, 142afa550) and posts events 2 and 3 to DAT_14ab7f658; first compound handler; must sort after _ADD_TRAIL_DECAL_INFO and before 5817 (estimated _ADD_TERRITORY_ACTIVITY, which then breaks order), so the noun is forced; engine word i"
}
```

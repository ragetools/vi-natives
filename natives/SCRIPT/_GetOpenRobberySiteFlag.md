---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_OPEN_ROBBERY_SITE_FLAG

```c
// 0x46C772BF4E1AA13F
BOOL _GET_OPEN_ROBBERY_SITE_FLAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04469240",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_OPEN_ROBBERY_SITE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (site hash, 0..3) -> bool; binary search of the sorted robbery table DAT_14ab76980 then one of four site checks 142dd8dc0/93e0/9490/9590 (entry count of type 2, state +0x18c, flags bit 4 / 0x400084, the last returns flag bit 23); must sort after _GET_NEAREST_ROBBERY_SITE and before GET_POSITION_BY_SIDE_OF_ROAD, the word OPEN is a guess"
}
```

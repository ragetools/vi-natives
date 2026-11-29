---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_STATIC_POINT_OF_TERRITORY

```c
// 0x6D8EA72D59D06D57
BOOL _GET_STATIC_POINT_OF_TERRITORY(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0C760",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_STATIC_POINT_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, index, &vec) -> bool: compound record (142ace490) index < +0x6c, copies the 16-byte vector +0x70+16*i (142afb360); looped with the count 0x3A0A; must sort after 0x8F3A (_GET_STATE_OF_ALL_TERRITORIES) and before GET_STATUS_OF_SAVE_HIGH_QUALITY_PHOTO"
}
```

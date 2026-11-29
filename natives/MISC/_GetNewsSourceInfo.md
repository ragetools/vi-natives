---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NEWS_SOURCE_INFO

```c
// 0xA68511918A064CEA
Any _GET_NEWS_SOURCE_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2660",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_NEWS_SOURCE_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &found) -> record ptr: 142f74e90 binary-searches the sorted 0x20-byte list DAT_1492dfbe8 +8/+0x10, default DAT_1492dff20; key is field [1] of the 0xDE4A record (a parent/group of the item); noun as 0xDE4A"
}
```

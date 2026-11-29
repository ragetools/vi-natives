---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _SCENARIO_LOCATION_SET_FLAGS

```c
// 0x9A32FF9998EAE7BC
void _SCENARIO_LOCATION_SET_FLAGS(unsigned int p0, int p1, int p2, int p3, int p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04461440",
 "calls": 17,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "UNKNOWN::_SCENARIO_LOCATION_SET_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, a, b, c, d, bool): location table 149e25070 (141522d20), requires state 3, sets properties 0x13/9/0xa/0xb (1444813e0) and calls the 142dd97e0 module with \"bank\" 0x3A15DB98; robberbankjob; bracket REQUEST_THREAD_EXIT..SCRIPT_THREAD_ITERATOR, words invented"
}
```

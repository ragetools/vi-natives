---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _SET_SUPPRESSED_FEATURE

```c
// 0xC5445812B8BAA3E4
void _SET_SUPPRESSED_FEATURE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04462A30",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UNKNOWN::_SET_SUPPRESSED_FEATURE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int 0..3, bool): 142b23b80(index & 3, bool) after a thread-state check; a mission pairs (1, 1) and (1, 0) around a vehicle sequence; bracket SET_STREAMING..0xD152, words invented"
}
```

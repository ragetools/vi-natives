---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_SAFE_NODE_SEARCH_RESULTS

```c
// 0xC4E5FA0D5FF2E6A0
BOOL _GET_SAFE_NODE_SEARCH_RESULTS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445ECC0",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_SAFE_NODE_SEARCH_RESULTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, &array) -> bool: 141899d90 copies the result entries (+0x130, count +0x12c) of the 4194 request into a script array; scripts spawn at the first entry's position and heading"
}
```

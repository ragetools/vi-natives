---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ALL_TAGGED_HASHES

```c
// 0x1BA1123A4512B84D
BOOL _GET_ALL_TAGGED_HASHES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E84A90",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ALL_TAGGED_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int nonzero, &array) -> bool: 143e4b1a0(0,buf) hash list copied into a script array; content unresolved"
}
```

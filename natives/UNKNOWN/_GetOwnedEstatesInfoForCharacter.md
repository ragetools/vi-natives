---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_OWNED_ESTATES_INFO_FOR_CHARACTER

```c
// 0x8CAFBB99DFF17B5F
Any _GET_OWNED_ESTATES_INFO_FOR_CHARACTER(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0445E5D0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_OWNED_ESTATES_INFO_FOR_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (kind 1, character or 0, bool) -> script array of 8-cell records (type 444C64693E7DF60F) via service 0x444c64693e7df60f and 1415b2b10; same arguments as AEC2 _GET_OWNED_ESTATES_FOR_CHARACTER, which returns only hashes; sorts after it"
}
```

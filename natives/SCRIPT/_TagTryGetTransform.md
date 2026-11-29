---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_TRY_GET_TRANSFORM

```c
// 0x425D8DB2F85D0FDD
BOOL _TAG_TRY_GET_TRANSFORM(int p0, int p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04468620",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_TRY_GET_TRANSFORM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14446edd0 calls 141ac0d90, the same core TAG_GET_TRANSFORM (141ac0b80) wraps: dispatch on every record type, writes position and rotation through the two pointers, returns bool; a second wrapper of the same lookup, so the word that distinguishes it is a guess"
}
```

---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _IS_AMBIENT_CHARACTER_ENABLED

```c
// 0xDC5C6EEADB8B5D41
BOOL _IS_AMBIENT_CHARACTER_ENABLED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF390",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_IS_AMBIENT_CHARACTER_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar info hash -> !(record byte +0x1a2); script calls 0x5B6ECB8753541626 when true and 0xBF1073DBCB86FCB9 when false, likely its setter pair"
}
```

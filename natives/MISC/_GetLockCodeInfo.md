---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LOCK_CODE_INFO

```c
// 0x0D3B02C0A1B2C9A8
BOOL _GET_LOCK_CODE_INFO(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445E290",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_LOCK_CODE_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, &obj) -> bool: 141d40120 finds the hash in map 14ab76a80 (0x88-byte entries) and copies +0x48 to f_8 and an int list (+0x50, count +0x70) to f_C..; used by robberbankjob/control-panel scripts; noun guessed"
}
```

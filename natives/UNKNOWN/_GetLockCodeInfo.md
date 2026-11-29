---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_LOCK_CODE_INFO

```c
// 0x0D3B02C0A1B2C9A8
BOOL _GET_LOCK_CODE_INFO(int p0, Any* p1);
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
 "estimate": "UNKNOWN::_GET_LOCK_CODE_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &obj) -> bool: 141d40120 finds the hash in robbery-manager map DAT_14ab76a80 (0x88 entries) and copies +0x48 to f_8 and the int list +0x50 (count +0x70) to f_C..; scripts switch on f_C..f_18, each 1..4 picking one of four tagged props: a code; noun guessed"
}
```

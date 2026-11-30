---
ns: DATAFILE
aliases: ["PARSEDDATA_TRY_GET_UINT"]
confidence: rage.tools estimate low
---
## _PARSEDDATA_TRY_GET_INT64

```c
// 0xBC20BCC96319F611
BOOL _PARSEDDATA_TRY_GET_INT64(int p0, int p1, Any p2, int p3);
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
 "rva": "0x03CD52A0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "DATAFILE::_PARSEDDATA_TRY_GET_INT64",
 "estimate_confidence": "low",
 "estimate_evidence": "Same lookup and the same 141a04160 reader as 0xEE78, written straight to *out: a type-5 entry yields a pointer from the file's string table; script Method_5 returns out or default; word guessed"
}
```

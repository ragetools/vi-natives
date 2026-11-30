---
ns: MISC
aliases: ["GET_LOCALIZED_STRING_FROM_LABEL"]
confidence: rage.tools estimate low
---
## _GET_LEGACY_STRING_HASH

```c
// 0xB328887994A50698
Any _GET_LEGACY_STRING_HASH(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E865E0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_LEGACY_STRING_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Script string chars passed to the GET_HASH_KEY-family helper with mode 0, 64-bit result; only native.cs wrappers converting a non-empty string (else 0L). Same shape as 0x953E (mode 6). Noun is a placeholder forced by the sort window."
}
```

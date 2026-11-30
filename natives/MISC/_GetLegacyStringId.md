---
ns: MISC
aliases: ["GET_LOG_CHANNEL_ENABLED"]
confidence: rage.tools estimate low
---
## _GET_LEGACY_STRING_ID

```c
// 0x1738B5FC246D29A8
int _GET_LEGACY_STRING_ID(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86640",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_LEGACY_STRING_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "Script string -> 32-bit id via a registry lookup with category 0x1e (shared with GET_WANTED_LEVEL_THRESHOLD's string helper); only native.cs wrappers converting a non-empty string (else 0). Noun is a placeholder."
}
```

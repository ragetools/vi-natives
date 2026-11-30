---
ns: MISC
aliases: ["GET_ENUM_VALUE_FROM_STRING"]
confidence: rage.tools estimate low
---
## _GET_DYNAMIC_HASH_STRING

```c
// 0x953E3D745EBD5F97
Any _GET_DYNAMIC_HASH_STRING(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E85310",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_DYNAMIC_HASH_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes a script string, passes its chars to the GET_HASH_KEY-family helper with mode 6, returns a 64-bit value. Only used by native.cs wrappers converting a non-empty string to a value (else 0L). Same shape as 0xB328 (mode 0). Noun guessed."
}
```

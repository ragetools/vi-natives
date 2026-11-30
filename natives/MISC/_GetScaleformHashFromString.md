---
ns: MISC
aliases: ["GET_SCRIPT_HASH_FROM_NAME"]
confidence: rage.tools estimate low
---
## _GET_SCALEFORM_HASH_FROM_STRING

```c
// 0x57DDE4CA53308CAD
Any _GET_SCALEFORM_HASH_FROM_STRING(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E877A0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCALEFORM_HASH_FROM_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "string -> GET_HASH_KEY's hasher with hash namespace index 10, 64-bit result; native.cs helper sets a typed HashString from a non-empty string. Only the namespaced-hash shape is known; the noun is a guess fitted to the window."
}
```

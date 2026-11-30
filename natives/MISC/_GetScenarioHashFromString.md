---
ns: MISC
aliases: ["GET_SCRIPT_ID_FROM_NAME"]
confidence: rage.tools estimate low
---
## _GET_SCENARIO_HASH_FROM_STRING

```c
// 0x355B7C1AFF13C265
int _GET_SCENARIO_HASH_FROM_STRING(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87800",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCENARIO_HASH_FROM_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "string -> 144fc2180 hasher with namespace index 0x18 (one-at-a-time style, 32-bit); native.cs helper sets a typed hash from a non-empty string. Noun is a guess fitted to the window."
}
```

---
ns: MISC
aliases: ["GET_SCRIPT_RUNNING_COUNT"]
confidence: rage.tools estimate low
---
## _GET_SCRIPT_HASH_FROM_STRING

```c
// 0x32B7558ED047F5E5
int _GET_SCRIPT_HASH_FROM_STRING(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87940",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCRIPT_HASH_FROM_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "string -> 144fc2180 hasher with namespace index 0x14 (32-bit); native.cs helper sets a typed hash from a non-empty string. Noun is a guess fitted to the window before _GET_SCRIPT_TIME_SCALE."
}
```

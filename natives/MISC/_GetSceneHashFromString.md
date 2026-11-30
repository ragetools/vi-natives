---
ns: MISC
aliases: ["GET_SCRIPT_INSTANCE_COUNT"]
confidence: rage.tools estimate low
---
## _GET_SCENE_HASH_FROM_STRING

```c
// 0x71824647B793C743
int _GET_SCENE_HASH_FROM_STRING(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87870",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCENE_HASH_FROM_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "string -> 144fc2180 hasher with namespace index 0x17 (32-bit); native.cs helper sets a typed hash from a non-empty string. Noun is a guess fitted to the window."
}
```

---
ns: OBJECT
aliases: ["_ADD_ASSET_REF_STUB"]
confidence: rage.tools estimate low
---
## _ADD_OBJECT_CLEANUP_HANDLE

```c
// 0xE37599FCCF24AC1C
void _ADD_OBJECT_CLEANUP_HANDLE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7E3F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_ADD_OBJECT_CLEANUP_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: handler only takes the script lock and returns; one gamemodes call in a teardown method beside stub 0x8800 on two handles; name only placed by sort order"
}
```

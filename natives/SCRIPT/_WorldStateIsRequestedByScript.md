---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _WORLD_STATE_IS_REQUESTED_BY_SCRIPT

```c
// 0x421665A2B8669A5F
BOOL _WORLD_STATE_IS_REQUESTED_BY_SCRIPT(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD9F00",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_WORLD_STATE_IS_REQUESTED_BY_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, script hash) -> bool: FUN_142f6e360 finds the hash in map DAT_14a9516a8/b0, FUN_143804550 tests the script hash in its +0x70 set; family with release 0x684AEED2590D8249 (FUN_141bf2130), request 0xAAFE, check 0x79E9 (IS < RELEASE < REQUEST < SCRIPT keeps their address order); world state is the earlier estimate's noun"
}
```

---
ns: PLAYER
aliases: ["_GET_LOCAL_PLAYER_IS_USING_ANY_ACTION_IN_MASK"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_INTERACTION_TYPE_IN_MASK

```c
// 0xAD3F87AD7F34AACB
BOOL _GET_LOCAL_PLAYER_INTERACTION_TYPE_IN_MASK(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFD80",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_INTERACTION_TYPE_IN_MASK",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517ad0 tests six hashes (bits 1..0x20) in the action library set +0xBF4/+0xBF8 via FUN_140bc3240 (entry +0x24 == hash, vtable +0x4A8 active); script passes mask 63 and bails out when true"
}
```

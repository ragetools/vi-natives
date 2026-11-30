---
ns: PLAYER
aliases: ["_SCRIPT_RELEASE_PLAYER_SYSTEM_HOLD"]
confidence: rage.tools estimate low
---
## _REVERT_PLAYER_CONTENT_SET

```c
// 0x1F8E421B2B0BE4E2
void _REVERT_PLAYER_CONTENT_SET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505EC0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_REVERT_PLAYER_CONTENT_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "(key hash): FUN_141dc5300(table 0x14a9ec928, category 6, key, {}, 0) removes the key from category 6 of a hold table; scripts pass mission keys (com_sfh_fltpk, ie_sexrb) in cleanup"
}
```

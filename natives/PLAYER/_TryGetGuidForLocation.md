---
ns: PLAYER
aliases: ["TRY_GET_PLAYER_CHARACTER_INFO"]
confidence: rage.tools estimate low
---
## _TRY_GET_GUID_FOR_LOCATION

```c
// 0xDEDAFF13C9A5FF1F
BOOL _TRY_GET_GUID_FOR_LOCATION(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509590",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_GUID_FOR_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450f210: looks the hash up in a swiss map of the location tables at 0x149e24e78 (groups 0x210, 32-byte entries) and copies a 16-byte value (GUID-sized, 2 cells) to out; false if absent. gamemodes/shared return early on false."
}
```

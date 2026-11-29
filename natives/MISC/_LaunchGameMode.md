---
ns: MISC
confidence: rage.tools estimate low
---
## _LAUNCH_GAME_MODE

```c
// 0xEC53DB2D723600CC
BOOL _LAUNCH_GAME_MODE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0F4D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_LAUNCH_GAME_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> status: thunk 142afe990 returns 8 unless hash == 0x1DE05EB0, then builds a key from the string \"Story000\" (0x1467896cc, 142afd3e0) and calls 142931d00 on singleton 14154c9a0; same mode manager DAT_14aae3b70 family as 0xDF21/0x505C/0x669E; gamemodes program calls it (result unused) with a GUID twin 0xA1ECCE88F4CC110F; verb guessed"
}
```

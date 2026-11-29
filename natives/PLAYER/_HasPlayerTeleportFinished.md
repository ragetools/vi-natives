---
ns: PLAYER
confidence: rage.tools estimate low
---
## _HAS_PLAYER_TELEPORT_FINISHED

```c
// 0x822CE9FAF9E9B7DE
BOOL _HAS_PLAYER_TELEPORT_FINISHED(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502730",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_HAS_PLAYER_TELEPORT_FINISHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> bool: thunk_FUN_143d62df0 (decompile halts; disassembly) works on the local player DAT_14ab56e38 unless FUN_143d5dfe0, its player info +0x1088 object, FUN_14285bcd0 and FUN_1406ca280; the teleport reading is the earlier estimate, not shown"
}
```

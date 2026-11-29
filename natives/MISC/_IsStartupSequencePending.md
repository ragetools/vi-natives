---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_STARTUP_SEQUENCE_PENDING

```c
// 0xF8878CED629208B4
BOOL _IS_STARTUP_SEQUENCE_PENDING();
```

## Return value

## Research
```json
{
 "rva": "0x03E93630",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_STARTUP_SEQUENCE_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: returns the byte 0x1498f84aa, set by 1421b6e20 while the state 0x1471275f8 waits in step 1 and cleared at step 2; 142f5a3d0 refuses while it is set; used next to SET_GAME_PAUSED"
}
```

---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IS_LOCAL_PLAYER_STATE_FLAG

```c
// 0x453AE3B23F2C6BF2
BOOL _GET_IS_LOCAL_PLAYER_STATE_FLAG();
```

## Return value

## Research
```json
{
 "rva": "0x03CD2210",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_LOCAL_PLAYER_STATE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: byte +0x2b5 of the object returned by vfunc +0x48 of DAT_14aad3ce0+8; one call site; bracket _GET_HOURS_FROM_SECONDS..0xA161 leaves GET_I*"
}
```

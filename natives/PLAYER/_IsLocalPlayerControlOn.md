---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_LOCAL_PLAYER_CONTROL_ON

```c
// 0x9F09554B2B2A8CCD
BOOL _IS_LOCAL_PLAYER_CONTROL_ON();
```

## Return value

## Research
```json
{
 "rva": "0x03C0ECD0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_LOCAL_PLAYER_CONTROL_ON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool via thunk 141d67320 (decompiler halts, unread); callers skip a hint (0xCF9DEF17) when false; estimate kept"
}
```

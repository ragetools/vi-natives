---
ns: PLAYER
confidence: rage.tools estimate low
---
## _HAS_ACTIVE_PATH_LINK

```c
// 0xF1249BCCAA424A1E
BOOL _HAS_ACTIVE_PATH_LINK();
```

## Return value

## Research
```json
{
 "rva": "0x04502620",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_HAS_ACTIVE_PATH_LINK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_145f18480 = DAT_14a951d58 != -1, the current index of the list manager DAT_14a951d08/d10 that 0x98DD and 0xE05F read; shared.cs requires it when a flag bit 2 is set"
}
```

---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_CORE_STATE_ACTIVE

```c
// 0xF43518F1377A2AB1
BOOL _IS_CORE_STATE_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x04502AD0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_CORE_STATE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_142065360 = FUN_144eec1e0(*DAT_14a02d000) = that manager first dword == 2; the manager also holds the script light records; meaning unknown"
}
```

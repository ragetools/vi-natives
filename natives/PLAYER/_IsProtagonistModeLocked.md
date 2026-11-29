---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PROTAGONIST_MODE_LOCKED

```c
// 0x7FDE211BF54D8DD8
BOOL _IS_PROTAGONIST_MODE_LOCKED();
```

## Return value

## Research
```json
{
 "rva": "0x045036B0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PROTAGONIST_MODE_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_1445156f0 = player manager DAT_14a94b7a8 byte +0x191, one of the two locks (+0x190 read by 0xD91F) the mode setter 0x3F29 honours before writing +0x194; sorts between _IS_PROTAGONIST_MODE_HIGH (0x618C) and _LOW (0x7604) of that family"
}
```

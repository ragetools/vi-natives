---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_ALL_POLICE_DISPATCH_DISABLED

```c
// 0xDBAEABF8D0727603
void _SET_ALL_POLICE_DISPATCH_DISABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8FF70",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_ALL_POLICE_DISPATCH_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> void: 14302e1d0 writes 7 (true) or 0 to +0x148 of the law global DAT_14a02e2c8; only introprologue (0 and 1); meaning of the 3-bit mask unread; between 0xC163 and 0xCC94"
}
```

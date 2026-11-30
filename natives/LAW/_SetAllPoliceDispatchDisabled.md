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
 "estimate_evidence": "writes 7 (true) or 0 into +0x148 of the law global 0x14a02e2c8, a 3-bit mask; only introprologue calls it (1 at start, 0 later)"
}
```

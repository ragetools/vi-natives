---
ns: PED
confidence: rage.tools estimate low
---
## _GET_COMBAT_GROUP_SIZE

```c
// 0x2DCDECD1DE3C225A
unsigned int _GET_COMBAT_GROUP_SIZE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1070",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PED::_GET_COMBAT_GROUP_SIZE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash) -> int at entry +0xe8 of the combat-group map 0x149e40c58; scripts compare it with 1 and 10; a count of some kind, members assumed"
}
```

---
ns: SCRIPT
aliases: ["_AMBIENT_FEATURE_ENABLE"]
confidence: rage.tools estimate low
---
## _ANNOUNCE_ACTIVITY_START

```c
// 0x652BC3636B839F7A
void _ANNOUNCE_ACTIVITY_START(BOOL p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BCB90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_ANNOUNCE_ACTIVITY_START",
 "estimate_confidence": "low",
 "estimate_evidence": "posts the same message pair as 0xA871, then checks list DAT_149e24e10 and special-cases id 0x8D41E8EA (sets a flag bit); shared script sets f_14 = true after it; subsystem unknown"
}
```

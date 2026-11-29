---
ns: MISC
confidence: rage.tools estimate low
---
## _AMBIENT_FEATURE_ENABLE

```c
// 0x652BC3636B839F7A
void _AMBIENT_FEATURE_ENABLE(BOOL p0, int p1, int p2);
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
 "estimate": "MISC::_AMBIENT_FEATURE_ENABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, id, int); 14263bc40 posts the same message pair with active byte 1, then 145229510 on DAT_149e24e10 and a special case for id 0x8D41E8EA; shared sets f_14 after it and submits a script event; sorts after its disable pair"
}
```

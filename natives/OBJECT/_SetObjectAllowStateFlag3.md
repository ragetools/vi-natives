---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OBJECT_ALLOW_STATE_FLAG_3

```c
// 0x86136ED3E98E15B0
void _SET_OBJECT_ALLOW_STATE_FLAG_3(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16FA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_ALLOW_STATE_FLAG_3",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, bool) -> CObject with +0x101 bit0: either queues a command on component 0x1e (140651480) or sets bit 3 of component (141967a40) +0xe0 and fires its callback +0x100(.., 3); the caller clears it on a carried prop among other flag setters; first of the SET_OBJECT_A.. run"
}
```

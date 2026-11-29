---
ns: TASK
confidence: rage.tools estimate low
---
## _RESET_AMBIENT_IN_VOLUME

```c
// 0x2E7A623E6370BD5A
void _RESET_AMBIENT_IN_VOLUME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044613A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "TASK::_RESET_AMBIENT_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume): 1415a98f0 gets the volume's shape and runs the same 1433f4640 + 14201e770 pair as 0x6BD9; called right before VOLUME.DELETE_VOLUME; sphere < volume keeps the twin order"
}
```

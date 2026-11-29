---
ns: MISC
confidence: rage.tools estimate low
---
## _DESTROY_OBJECTS_IN_VOLUME

```c
// 0x7E91805A03AEDDFF
void _DESTROY_OBJECTS_IN_VOLUME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E83B50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_DESTROY_OBJECTS_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: volume arg (after _CLEAR_VOLUME_AREA), gets volume bounds (vfunc+0x60) and runs entity iterator 140637630 with callback 143eb6410 acting on type-4 (object) entities; operation on the object not resolved; bracket DESTROY_ITEMSET.._DISABLE_INCIDENTS_THIS_FRAME"
}
```

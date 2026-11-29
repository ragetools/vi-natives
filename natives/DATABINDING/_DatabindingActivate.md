---
ns: DATABINDING
confidence: rage.tools estimate low
---
## _DATABINDING_ACTIVATE

```c
// 0x97EEEEFD6783B02A
BOOL _DATABINDING_ACTIVATE();
```

## Return value

## Research
```json
{
 "rva": "0x044BBCB0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "DATABINDING::_DATABINDING_ACTIVATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0/1 bool; 1444f9740: DAT_149e24de0 -> 1422de4a0(obj, 0) runs a one-time init guarded by +0x1bc and returns true when it ran; called first in UI screen constructors in shared before _DATABINDING_REGISTER_OBJECT; first handler of its run, sorts before 0x21A883569B05C95E and DATABINDING_ADD_DATA_BOOL_BY_HASH"
}
```

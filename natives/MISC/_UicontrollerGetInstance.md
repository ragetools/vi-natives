---
ns: MISC
confidence: rage.tools estimate low
---
## _UICONTROLLER_GET_INSTANCE

```c
// 0x38BD81969E74099C
Any _UICONTROLLER_GET_INSTANCE();
```

## Return value

## Research
```json
{
 "rva": "0x044CD400",
 "calls": 15,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_UICONTROLLER_GET_INSTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ()->object: FUN_1444cf580 ensures script class 0x3CD727ECA16C505B (FUN_1444cf5e0) and returns the shared refcounted instance DAT_149e249b8; scripts keep it at init (f_3D0, f_440) and call Method_1(obj,0/1), Method_6(obj,0,1,90,-80), Method_7(obj,4); class purpose unknown, noun invented to keep order"
}
```

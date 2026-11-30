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
 "estimate_evidence": "() -> object: 1444cf580 ensures script class 0x3CD727ECA16C505B (1444cf5e0) and returns the shared refcounted instance at 149e249b8; scripts keep it and call its Method_2/3/6(..., 90.0, -80.0)/7. Noun guessed."
}
```

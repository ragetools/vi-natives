---
ns: PLAYER
confidence: rage.tools estimate low
---
## _TRIGGER_SCRIPTED_REQUEST

```c
// 0x16C336425232BA14
BOOL _TRIGGER_SCRIPTED_REQUEST(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04509530",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_TRIGGER_SCRIPTED_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450f560 builds a request {int id, flag 1, two bytes from the struct} and submits it via FUN_143d5dcb0, which works on the local player ped's +0x1088 component and shares callees with RESURRECT_PED. story000 passes {f_7C,0,0}."
}
```

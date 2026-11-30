---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_INSTANCE_CALLBACK

```c
// 0x5860304CCB943C5F
void _SET_INSTANCE_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8FDD0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(delegate or 0) -> 145b6f980 stores a script function reference in a global slot (DAT_14a922d68 handlers); gamemodes registers new System.Delegate(this, func) and passes 0 on dispose beside the instance natives"
}
```

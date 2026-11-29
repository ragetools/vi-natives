---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SUBMIT_SCRIPT_EVENT_TO_THREAD

```c
// 0x9B712EB409038D31
void _SUBMIT_SCRIPT_EVENT_TO_THREAD(Any* p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04465250",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(&data, System.Type, int) -> 14447b520 -> 1412cb120, the event builder shipped _SUBMIT_SCRIPT_EVENT (next handler) reaches via 1412cb0f0 (Type id +0x18, size +0x70, pushed through DAT_149df7890 vtable+8); arg2 0 defaults to the current thread id (144f61e80); scripts pass 0; X_SUFFIX sorts before X"
}
```

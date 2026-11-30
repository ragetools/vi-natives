---
ns: BUILTIN
confidence: rage.tools estimate low
---
## _SET_THIS_SCRIPT_STATE_CALLBACK

```c
// 0xE45695FB6E92CCDA
void _SET_THIS_SCRIPT_STATE_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03DDF210",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "BUILTIN::_SET_THIS_SCRIPT_STATE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(delegate or 0): 0x143ddf920 unregisters the thread's previous subscription (thread +0x2b4) and registers the new delegate; scriptbase passes this.f_28.func_01FE7F and later 0; between _GET_TYPE_HANDLE and SET_THIS_THREAD_PRIORITY"
}
```

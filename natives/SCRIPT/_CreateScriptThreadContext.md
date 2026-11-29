---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _CREATE_SCRIPT_THREAD_CONTEXT

```c
// 0x584E70EE794A16F5
Any _CREATE_SCRIPT_THREAD_CONTEXT(Any p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x029CC220",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_CREATE_SCRIPT_THREAD_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object[] args, bool, hash 0xCD023207/0x1CE04F7F) -> script object: 1429ce220 allocates from DAT_147bc4d80, 1429ced60 stores vtable 146308330, the args array, the current thread id (+0x48) and kind 3/4 (4 when hash 0x1CE04F7F); called in scriptbase/worldevents start-up right after SET_THIS_THREAD_PRIORITY with the copied launch args; noun is a guess"
}
```

---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _CALL_SCRIPT_THREAD_METHOD

```c
// 0x57CD9BE02CC675FC
Any _CALL_SCRIPT_THREAD_METHOD(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x029CC430",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(thread id, method hash, object[] args) -> object; call sites guard with SCRIPT.IS_THREAD_ACTIVE(thread) then 57CD(thread, 0x4E379D91, new Object[1]{boxed struct}) and unbox result->f_8; native.cs wraps it as a generic invoke"
}
```

---
ns: SCRIPT
aliases: ["_CALL_SCRIPT_THREAD_METHOD"]
confidence: rage.tools exe-ghidra-medium
---
## _INVOKE_SCRIPT_THREAD_METHOD

```c
// 0x57CD9BE02CC675FC
Any _INVOKE_SCRIPT_THREAD_METHOD(int p0, int p1, Any p2);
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
 "evidence": "1429cd780: finds thread (1429cda40), looks the method hash up in its table and calls it with the object[] args, returns boxed result; scripts guard with IS_THREAD_ACTIVE; Call sorted before GET_EVENT_DATA, handler is after it"
}
```

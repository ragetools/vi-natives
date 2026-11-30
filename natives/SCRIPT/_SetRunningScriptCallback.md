---
ns: SCRIPT
aliases: ["_SET_RESTORE_CALLBACK"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_RUNNING_SCRIPT_CALLBACK

```c
// 0x0A448C7BE12A8065
void _SET_RUNNING_SCRIPT_CALLBACK(Any* callback);
```

## Parameters
* **callback**:

## Research
```json
{
 "rva": "0x03E914E0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Marks the script-heap delegate live and stores it for the current script thread (thread id from TLS, 145c20b00/141e0fd40); 0 clears it. shared.cs sets a method delegate on run and clears it with 0 in cleanup. | adjudicated (new)"
}
```

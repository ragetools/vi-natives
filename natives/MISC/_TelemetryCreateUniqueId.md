---
ns: MISC
aliases: ["_TELEMETRY_CREATE_SCRIPT_ID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TELEMETRY_CREATE_UNIQUE_ID

```c
// 0x7BF16C28C4E2235D
Any _TELEMETRY_CREATE_UNIQUE_ID(int threadId, Any p1, Any p2, BOOL p3);
```

## Parameters
* **threadId**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044CAAF0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "141993fd0 looks the thread record up, calls a vfunc unless state 7, then 141994070 fills 8 bytes from a locked generator with retry; the one script passes GET_ID_OF_THIS_THREAD and stores the 8-byte value as a record id, later set as an int64 field via 0xBA77 | third blind reading agrees: _TELEMETRY_GET_UNIQUE_ID"
}
```

---
ns: PERSCHAR
aliases: ["_ALLOW_PERSCHAR_SCHEDULE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ALLOW_PERSCHAR_STREAMING

```c
// 0xBF1073DBCB86FCB9
void _ALLOW_PERSCHAR_STREAMING(Hash perschar);
```

## Parameters
* **perschar**:

## Research
```json
{
 "rva": "0x04BC67F0",
 "calls": 64,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Clears flag byte +0x1a2 of the perschar record and children; called with a perschar hash after ENABLE_PERSISTENT_CHARACTER and TASK_PERSISTENT_CHARACTER. | third blind reading agrees: _ALLOW_PERSCHAR_STREAMING_BY_HASH"
}
```

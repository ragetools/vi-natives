---
ns: MISC
confidence: rage.tools exe-behaviour+list
---
## DEACTIVATE_GOAL_CONTEXT

```c
// 0xEB6E2CA502645108
void DEACTIVATE_GOAL_CONTEXT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06EA0",
 "calls": 4383,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "RDR2 name; bracket CREATE_TRACKED_POINT..DELETE_ENTITY; hash -> void, removes the hash from the current thread's set (FUN_140ade020, map DAT_147bc5d20, TLS thread id +0x348); exact pair of A2BD (same hashes, 2884 calls); the other bracket name DEACTIVATE_COMPANION_ANALYSIS is ped/group work"
}
```

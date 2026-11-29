---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _FORCE_SPAWN_PERSCHAR_ASYNC

```c
// 0x6938061DC7C7076C
Any _FORCE_SPAWN_PERSCHAR_ASYNC(Entity p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCA2A0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(perschar, delegate, line) -> Task: resolves the perschar (FUN_140445600), creates a task (FUN_14192d3c0) and spawns via FUN_1416c3ec0, the core _FORCE_SPAWN_PERSCHAR (0x88668B8DF3523C56) calls; scripts pass 0xCFF4391AEED220A9(hash) and wait on Task.IsCompleted; sorts just before _FORCE_SPAWN_PERSCHAR"
}
```

---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _TEXT_BLOCK_REQUEST_ASYNC

```c
// 0x42687BA33EC86A16
Any _TEXT_BLOCK_REQUEST_ASYNC(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044CB410",
 "calls": 54,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(hash, token, int)->Task: 1444d4300 runs TEXT_BLOCK_REQUEST's own path (FUN_1429ead30 slot, FUN_1419cd340, vfunc +0x98 of FUN_140a54d90) and also builds a task object (FUN_141acdb30/FUN_145906930), else FUN_143ceb150 (completed task); every call site tests System.Threading.Tasks.Task.get_IsCompleted on the result; REQUEST_ASYNC sorts after IS_STREAMED and before REQUEST (underscore below end); 3rd"
}
```

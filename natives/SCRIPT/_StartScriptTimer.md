---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _START_SCRIPT_TIMER

```c
// 0x61AFCD525911DC6C
Any _START_SCRIPT_TIMER(int p0, int p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E925B0",
 "calls": 48,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(time type 1..3, ms, cancel token, caller line) -> Task: FUN_145bd3150 takes the current thread (FUN_144f61e80/f30) +0x428 timer list and adds an entry (FUN_145bd31a0); scripts await the Task (Task.get_IsCompleted) with 100..5000 ms; the awaitable sibling of _REGISTER_SCRIPT_TIMER; between 0x55BA and _STOP_SCRIPT_TIMER"
}
```

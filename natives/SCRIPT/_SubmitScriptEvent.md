---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SUBMIT_SCRIPT_EVENT

```c
// 0xE220C2324E227F3C
void _SUBMIT_SCRIPT_EVENT(Any* p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04465310",
 "calls": 1365,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "handler passes arg0 (event data ptr, script-stack write-barrier) and arg1 Type (id at +0x18, size at +0x70) to 1412cb120, which builds an event object and pushes it through the event manager's vtable+8 (DAT_149df7890); arg2 (player bitset built from GET_PLAYER_INDEX in scripts) is never read; scripts call (&data, System.Type.GetTypeFromHandle(N), &playerBits); GTA V's TRIGGER_SCRIPT_EVENT sorts ou"
}
```

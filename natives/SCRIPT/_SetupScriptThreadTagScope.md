---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SETUP_SCRIPT_THREAD_TAG_SCOPE

```c
// 0x1739EA0648CE27FD
void _SETUP_SCRIPT_THREAD_TAG_SCOPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E92240",
 "calls": 1402,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(thread, value): FUN_143e95060 stores value at thread +0x424 and in the map keyed by the thread's 16-byte id (+0x410) via 1429e1b70; new: in 1338 of 1402 sites the value is the scope just applied by 0xF65641B2394B19A1 (types 0..3 on, mode 3) and flushed by _TAG_FLUSH_DEACTIVATED_SCOPES, called as (GET_ID_OF_THIS_THREAD(), scope), so it records the thread's current tag scope; verb SETUP_ is forced "
}
```

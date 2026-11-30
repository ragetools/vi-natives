---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _LOAD_SCRIPT_MODULE_ASYNC

```c
// 0x9F27CDC3B3F9CCBF
Any _LOAD_SCRIPT_MODULE_ASYNC(Any p0, int typeHandle);
```

## Parameters
* **p0**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04503E00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Looks a type id up in the thread context's sorted table (+0x144 count, +0x148 entries) and builds an awaitable task object; scripts await it with (0, typeof(T).TypeHandle) then check the result. | blind second reading: _LOAD_SCRIPT_ASSET_ASYNC"
}
```

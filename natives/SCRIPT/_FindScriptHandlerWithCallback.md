---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _FIND_SCRIPT_HANDLER_WITH_CALLBACK

```c
// 0xD833EE07CA6271BA
int _FIND_SCRIPT_HANDLER_WITH_CALLBACK(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FEAE0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(id, delegate, &handle) -> int: script-object range check on the delegate, FUN_1420f4e80 -> FUN_141456480(&id, &delegate, &true, &out) over table DAT_147bc4e38: entry key +4 == id with a callback, out = entry +0, returns entry +0xC; 0 makes shared register its own record; 0xCF43 is the same call without a callback (X_WITH_CALLBACK sorts directly before X)"
}
```

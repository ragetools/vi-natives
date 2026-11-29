---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _ASSISTED_MOVEMENT_GET_ROUTE_PROGRESS

```c
// 0x8D79ED3867FA90AD
int _ASSISTED_MOVEMENT_GET_ROUTE_PROGRESS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FC970",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(int* outIndex) -> int: local-player assisted-movement controller (FUN_14451bf70, task 0xE +0x5F8, the one _ASSISTED_MOVEMENT_SET_STRENGTH uses); when the route flag +0x11F3 is set writes +0x1140 to the out arg and returns +0x1124, else -1; script tests out >= result - 2 (near the end) after 0x16D2"
}
```

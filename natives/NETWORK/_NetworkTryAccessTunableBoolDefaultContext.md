---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_TRY_ACCESS_TUNABLE_BOOL_DEFAULT_CONTEXT

```c
// 0x455AEFACDC8EA909
BOOL _NETWORK_TRY_ACCESS_TUNABLE_BOOL_DEFAULT_CONTEXT(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C17EA0",
 "calls": 804,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tunable hash, default bool) -> bool: FUN_144c18700 takes the default context from DAT_14aae3b70+0x40, then calls FUN_144c18770, the worker that NETWORK_TRY_ACCESS_TUNABLE_BOOL_HASH (the adjacent next handler) calls with an explicit context; sorts BOOL_D < BOOL_HASH"
}
```

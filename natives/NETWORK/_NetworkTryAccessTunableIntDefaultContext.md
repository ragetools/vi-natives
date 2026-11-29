---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_TRY_ACCESS_TUNABLE_INT_DEFAULT_CONTEXT

```c
// 0x5CC58B425D05D95C
int _NETWORK_TRY_ACCESS_TUNABLE_INT_DEFAULT_CONTEXT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C17FC0",
 "calls": 173,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tunable hash, default int) -> int: default context (FUN_144c18700), then FUN_144c186c0, the worker of NETWORK_TRY_ACCESS_TUNABLE_INT_HASH (the next named handler); literals 600000, 30000 and 10 are defaults; sorts between BOOL_HASH and INT_HASH"
}
```

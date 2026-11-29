---
ns: NETWORK
confidence: rage.tools exe-behaviour
---
## _NETWORK_TRY_ACCESS_TUNABLE_FLOAT_DEFAULT_CONTEXT

```c
// 0x69C5F4C25BE3A6C6
float _NETWORK_TRY_ACCESS_TUNABLE_FLOAT_DEFAULT_CONTEXT(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C17F60",
 "calls": 33,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tunable hash, default float) -> float: 144c18720 adds the default context from 144c18700 to the hash and reads 1419bce20(key, default), the shape of _NETWORK_TRY_ACCESS_TUNABLE_BOOL_DEFAULT_CONTEXT and _INT_DEFAULT_CONTEXT; callers pass float defaults (50.0, -60.0, 0.1); sorts between NETWORK_TRY_ACCESS_TUNABLE_BOOL_HASH and _NETWORK_TRY_ACCESS_TUNABLE_INT_DEFAULT_CONTEXT"
}
```

---
ns: NETWORK
confidence: rage.tools exe-behaviour+list
---
## GET_CLOUD_TIME_AS_INT

```c
// 0x0067EE82A39D21CF
unsigned int GET_CLOUD_TIME_AS_INT();
```

## Return value

## Research
```json
{
 "rva": "0x04C13370",
 "calls": 112,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> int: FUN_145206a00 = FUN_14034c8c0 (server POSIX ms when synced, else local, refreshed every 60 s) / 1000; scripts store it as a timestamp beside _GET_SECONDS_SINCE_BASE_YEAR; sorts GET_CLOSEST_OBJECT_OF_TYPE < GET_CLOUD < GET_NETWORK_TIME_ACCURATE; CONFLICT: the name is held by 0x3F87DCBC45A6BB22 (model-verified-medium), whose handler returns a string and sits in a _UI_PROMPT_ run"
}
```

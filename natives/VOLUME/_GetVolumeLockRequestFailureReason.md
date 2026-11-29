---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _GET_VOLUME_LOCK_REQUEST_FAILURE_REASON

```c
// 0x48D47A74CAE28E47
unsigned int _GET_VOLUME_LOCK_REQUEST_FAILURE_REASON(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87670",
 "calls": 46,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "lock request id -> 141908030(DAT_14a4bbff8, id); every caller reads it only when GET_VOLUME_LOCK_REQUEST_STATUS returns 3; between GET_VOLUME_COORDS and GET_VOLUME_LOCK_REQUEST_STATUS"
}
```

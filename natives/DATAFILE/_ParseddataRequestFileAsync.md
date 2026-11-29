---
ns: DATAFILE
confidence: rage.tools exe-behaviour-medium
---
## _PARSEDDATA_REQUEST_FILE_ASYNC

```c
// 0xBE0CD35CB9D2103D
Any _PARSEDDATA_REQUEST_FILE_ASYNC(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CD5010",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(file hash, ?, int 32693) -> Task: 143ce0b20 checks 0x9E8E's registry, loads through the DAT_14aad45a0 vfunc +0x18 (the _PARSEDDATA_LOAD_FILE_HASH path) and returns a task that completes on load, else a failed task; sorts between _PARSEDDATA_LOAD_FILE_HASH and _PARSEDDATA_UNLOAD_FILE"
}
```

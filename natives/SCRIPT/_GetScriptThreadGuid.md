---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_THREAD_GUID

```c
// 0x6FBAC3921B05138F
Entity _GET_SCRIPT_THREAD_GUID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445F2C0",
 "calls": 10376,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "(thread id) -> 2 cells: returns the 16-byte value at thread +0x410 unless the thread state +0x344 is 4..7, else zero; called as (GET_ID_OF_THIS_THREAD()) and passed on as a context argument; the same +0x410 keys the global map 0x1739 writes; between _GET_SCENARIO_POINT_TYPE and GET_SHAPE_TEST_RESULT_INCLUDING_MATERIAL"
}
```

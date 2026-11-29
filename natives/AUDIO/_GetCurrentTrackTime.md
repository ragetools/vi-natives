---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_TRACK_TIME

```c
// 0x9F04FC8DDB7DC4CA
float _GET_CURRENT_TRACK_TIME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3DF0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(station hash) -> float: current track FUN_1451d3b90 = clock - start(+0x80) + offset(+0x88), clamped >=0, or the playing sound's time; this is the vfunc+0x88 position that _GET_CURRENT_TRACK_TIME_REMAINING subtracts from the duration; X_SUFFIX < X so TIME sorts right after TIME_REMAINING"
}
```

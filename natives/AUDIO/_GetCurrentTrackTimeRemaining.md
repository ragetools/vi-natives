---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_TRACK_TIME_REMAINING

```c
// 0xC5B48E0FBDE625BF
float _GET_CURRENT_TRACK_TIME_REMAINING(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3D90",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144c08ed0: same station lookup and current track, 141f74620 = vfunc+0x90 minus vfunc+0x88 (duration - position, double) -> float; scripts test < 3.0 and > 1.0 seconds"
}
```

---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _SKIP_RADIO_CURRENT_TRACK_TO_TIME

```c
// 0xB5F36A8274590B89
BOOL _SKIP_RADIO_CURRENT_TRACK_TO_TIME(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF97B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(station hash, seconds) -> bool: current track (140074630); if 0 <= t < duration (144fc4550) it skips the station by t - position (1451d3b90) through 14243d2d0; scripts pass 0x48548C26 and a stored time; sorts before SKIP_RADIO_FORWARD"
}
```

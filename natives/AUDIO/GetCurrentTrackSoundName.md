---
ns: AUDIO
confidence: rage.tools exe-behaviour+list-medium
---
## GET_CURRENT_TRACK_SOUND_NAME

```c
// 0x82C12348BE8EF532
int GET_CURRENT_TRACK_SOUND_NAME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3D20",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144c08f20: station lookup by hash in DAT_14ab5cdf8 (1409c9040 accepts joaat \"Random\" 0xEBE23568), current track (145103000) +0x2f8 -> +8 hash; arg is the station hash 3834 returns (0x48548C26); GTA V name fits the bracket and sorts before C5B4"
}
```

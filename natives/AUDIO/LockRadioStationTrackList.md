---
ns: AUDIO
confidence: rage.tools exe-behaviour+list
---
## LOCK_RADIO_STATION_TRACK_LIST

```c
// 0x22D9B7EEC3D13712
void LOCK_RADIO_STATION_TRACK_LIST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF6D70",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(station hash, track-list hash): station 1409c9040(DAT_14ab5cdf8) -> 1424618b0 resolves the list as game object type 0x11 and sets lock bit 0x1; scripts toggle it against UNLOCK_RADIO_STATION_TRACK_LIST (0x244B) over the same (station, list) records (0x947D func_07EA8F/07EB4F); X_TRACK_LIST sorts before X so it precedes 4F4A"
}
```

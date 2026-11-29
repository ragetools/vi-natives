---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _UNLOCK_RADIO_STATION

```c
// 0xEE3CB3E2D33ED8E3
void _UNLOCK_RADIO_STATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA820",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "station hash -> 144bfafb0: station by hash in DAT_14ab5cdf8 (1409c9040, as UNFREEZE_RADIO_STATION and UNLOCK_RADIO_STATION_TRACK_LIST use), 142460ab0(station+0x360, 0) clears lock state 4 in bits 2-3 of +1 and marks radio+0x978 dirty; handler 0x4F4A39ADD16BF546 (0x4bf6dc0, just after KNOCK_PED_OFF_VEHICLE, so LOCK_) calls 142460ab0(...,1); ends the run after UNLOCK_RADIO_STATION_TRACK_LIST (X_SUFF"
}
```

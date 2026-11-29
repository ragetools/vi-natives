---
ns: AUDIO
confidence: rage.tools exe-behaviour+list
---
## UNLOCK_RADIO_STATION_TRACK_LIST

```c
// 0x244BE52884A66C63
void UNLOCK_RADIO_STATION_TRACK_LIST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BFA7D0",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(station hash, track list hash): station from DAT_14ab5cdf8 (1409c9040) -> 142461ab0(station,&list) adds the list hash to a unique hash array; callers pass Global_8 (the station also given to UNFREEZE_RADIO_STATION) and a second hash; sorts right after UNLOCK_MISSION_NEWS_STORY (UNLOCK_R > UNLOCK_M); GTA V 2-parameter signature fits"
}
```

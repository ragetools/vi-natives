---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_RADIO_STATION

```c
// 0x383462BD52AD0E50
int _GET_ENTITY_RADIO_STATION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF40D0",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "144c08790: entity audio object (141be5130 or 14245d1b0) +0x1c0 -> +0x360 -> +8 hash; result compared with 0x48548C26 and fed to 82C1 (station lookup in DAT_14ab5cdf8) in gamemodes, near GET_RADIO_STATION_NAME / GET_NUM_UNLOCKED_RADIO_STATIONS"
}
```

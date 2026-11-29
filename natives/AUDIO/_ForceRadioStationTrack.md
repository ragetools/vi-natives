---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _FORCE_RADIO_STATION_TRACK

```c
// 0x998A94AA11CD5714
void _FORCE_RADIO_STATION_TRACK(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF3AE0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(station hash, track hash): station via FUN_1409c9040, track as game object type 0x12 (store 2), FUN_142460c80 builds an entry from its refs (+8,+0xC type 0xF, +0x10 type 0x1C) and floats +0x14/+0x18 and queues it on the station; scripts call FREEZE_RADIO_STATION, this, UNFREEZE_RADIO_STATION; SET_RADIO_TRACK would sort above FREEZE"
}
```

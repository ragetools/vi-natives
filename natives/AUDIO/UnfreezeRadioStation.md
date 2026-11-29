---
ns: AUDIO
confidence: rage.tools exe-behaviour+list
---
## UNFREEZE_RADIO_STATION

```c
// 0xC84DC8F4AF232CC2
void UNFREEZE_RADIO_STATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA730",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "radio station pool DAT_14ab5cdf8 by hash (1409c9040; joaat random 0xEBE23568 picks one) -> 145caaca0 clears station+0x650 when it is 1; FREEZE_RADIO_STATION (0xEC7A) calls 145cab390 which sets the same byte to 1; sorts just before UNLOCK_MISSION_NEWS_STORY; callers pass the station hash later given to 0x244B"
}
```

---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _LOCK_MISSION_NEWS_STORY

```c
// 0xB678156C2721AF31
void _LOCK_MISSION_NEWS_STORY(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF6D20",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash) -> 142462c00(DAT_14ab5cdf8): finds the entry in the news-story list +0x87c/+0x880 (14245b5d0) and clears bit0 of entry+4 (14245b600); UNLOCK_MISSION_NEWS_STORY (0xDB74) calls 1424629c0 on the same list and sets bit0; called next to IS_MISSION_NEWS_STORY_UNLOCKED; sorts before LOCK_RADIO_STATION_*"
}
```

---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _RESUME_SCRIPTED_CONVERSATION

```c
// 0xBA72CB3202816A36
void _RESUME_SCRIPTED_CONVERSATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF8200",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(conversation id): conversation (142aa6c00 on DAT_14ab739c0) with state +0x19c >= 3 -> 142aa4160(conv, line = +0x108 -> +0x54) restarts it at the stored line; called right after STOP_SCRIPTED_CONVERSATION; GTA V RESTART_SCRIPTED_CONVERSATION fits better but is taken by 0xE7E7 at 0x4BFA870, whose place (after UNLOCK_RADIO_STATION_TRACK_LIST) cannot sort as RESTART_"
}
```

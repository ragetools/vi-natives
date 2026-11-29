---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _PRELOAD_SCRIPTED_CONVERSATION

```c
// 0x2CD66CE71C0564AB
int _PRELOAD_SCRIPTED_CONVERSATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF7260",
 "calls": 841,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "conversation by id: sets load-request bit 4 in +0x218 (the bit the load step FUN_142a97060 sets) and returns +0x1a0, the load result that step writes (0 failed, 1 loaded, 2 pending; 2 when not found); called right after CREATE_NEW_SCRIPTED_CONVERSATION before lines are added; GTA V PRELOAD_SCRIPT_CONVERSATION takes 4 BOOLs so it is not reused; only a PRELOAD name fits PLAY_SC..PREPARE_MUSIC_EVENT"
}
```

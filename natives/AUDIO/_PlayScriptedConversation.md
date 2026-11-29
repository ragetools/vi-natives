---
ns: AUDIO
confidence: rage.tools exe-behaviour
---
## _PLAY_SCRIPTED_CONVERSATION

```c
// 0x8B8397A4EF56FD70
unsigned int _PLAY_SCRIPTED_CONVERSATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF7140",
 "calls": 1851,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_144c05aa0: conversation by id (mgr DAT_14ab739c0, FUN_142aa6c00), sets request bits 4 and 8 in +0x218 and returns the state mapped from +0x19c (1 running, 2, 3/4 done) or 5 when there is no conversation; callers run CREATE_NEW_SCRIPTED_CONVERSATION then call it when their play-now flag is set, feeding the result only to an empty debug stub; sorts PAUSE_SCRIPTED_CONVERSATION < PLAY_SC < PLAY_SO"
}
```

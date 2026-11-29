---
ns: AUDIO
confidence: rage.tools exe-behaviour+list
---
## RESTART_SCRIPTED_CONVERSATION

```c
// 0xE7E736536514D7A2
void RESTART_SCRIPTED_CONVERSATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA870",
 "calls": 367,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "conversation by id (142aa6c00 over DAT_14ab739c0) -> clears pause flag 0x10 at +0x218, the flag PAUSE_SCRIPTED_CONVERSATION sets (142a993d0): the GTA V restart-after-pause; its C++ command was renamed in GTA VI, so it sorts among UN* and is no order anchor"
}
```

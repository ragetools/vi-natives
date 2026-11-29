---
ns: UIAPPS
confidence: rage.tools exe-behaviour-medium
---
## _SET_UIAPP_EVENT_HANDLER

```c
// 0x5CD6498ACC3ED36E
void _SET_UIAPP_EVENT_HANDLER(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CD200",
 "calls": 21,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(appHash, event 0..9, delegate): FUN_1444d0f10 rejects event>9 and posts (hash, event, delegate) to the UI app manager DAT_149e24998 (FUN_14583f040), the manager _CLOSE_ALL_UIAPPS reads; scripts register events 0, 3 and 9 with virtual methods 4/5/6; remover is 0x9C29E2041DC3644D (same manager, event<10); app hashes pause_menu/map by joaat"
}
```

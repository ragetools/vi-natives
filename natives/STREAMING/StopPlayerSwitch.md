---
ns: STREAMING
confidence: rage.tools exe-behaviour+list-medium
---
## STOP_PLAYER_SWITCH

```c
// 0xF96536DD12A0B022
void STOP_PLAYER_SWITCH();
```

## Research
```json
{
 "rva": "0x04464E70",
 "calls": 13,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "0 args, void: 14447bda0 runs 14265ad30 only when 1451ed070() is true; every script call sits inside if (IS_PLAYER_SWITCH_IN_PROGRESS()); GTA V STOP_PLAYER_SWITCH (void, no args) sorts in STAT_ID_SET_INT..SUBMIT_SCRIPT_EVENT after the 0xB42B slot and is not taken"
}
```

---
ns: STATS
aliases: ["STATS_START_SESSION"]
confidence: rage.tools exe-behaviour+list
---
## STAT_SET_CHEAT_IS_ACTIVE

```c
// 0xFB5814D79144F589
void STAT_SET_CHEAT_IS_ACTIVE();
```

## Research
```json
{
 "rva": "0x04464940",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() void: 14447bf60 = 141c9ade0(DAT_14a922f98, DL=1), which stores the bool at +0x200c and +0x2010 = (bool ? now DAT_14abbef40 : 0): exactly the GTA V command's SetCheatIsActive(true) (cheat flag plus activation timer, timer 0 when off); story000 calls it every frame from a delegate while its mode bit 8 is on, which the GTA V timer-expiry design needs; the other zero-argument candidates reset stats"
}
```

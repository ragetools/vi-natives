---
ns: PLAYER
confidence: rage.tools exe-behaviour+list
---
## GET_TIME_SINCE_LAST_DEATH

```c
// 0xC8DE3428BE5FEAE4
int GET_TIME_SINCE_LAST_DEATH();
```

## Return value

## Research
```json
{
 "rva": "0x04502130",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> int: FUN_144516230 = game timer DAT_14abbef40 - DAT_149e24f24, or -1 when it is 0; FUN_145f183e0 (only caller native 0x5B05B42C8B16249B) writes f20 when the respawn reason f_228 == joaat(\"arrest\") and f24 otherwise, so f24 is the death time; GTA V name and signature, untaken, sorts just before GET_TIME_SINCE_PLAYER_*; nothing reads f20, so no arrest getter exists"
}
```

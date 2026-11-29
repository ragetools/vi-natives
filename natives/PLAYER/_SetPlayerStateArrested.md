---
ns: PLAYER
confidence: rage.tools exe-behaviour
---
## _SET_PLAYER_STATE_ARRESTED

```c
// 0x2901BF954B911492
void _SET_PLAYER_STATE_ARRESTED();
```

## Research
```json
{
 "rva": "0x03E90F30",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> void: 143e95d70 calls 141c69ab0(local player info, 2), which stores 2 in player info +0xb8 with the time in +0xbc; IS_PLAYER_PLAYING (1429e10c0) is false for states 1 and 2, the GTA V CPlayerInfo states HASDIED / HASBEENARRESTED; scripts call it on arrest after _SET_GAMEPLAY_STATE_MODE(2); ARRESTED < DEAD < PLAYING matches the handler order"
}
```

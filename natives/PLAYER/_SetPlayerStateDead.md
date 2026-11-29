---
ns: PLAYER
confidence: rage.tools exe-behaviour
---
## _SET_PLAYER_STATE_DEAD

```c
// 0x307EF1D689D879F5
void _SET_PLAYER_STATE_DEAD();
```

## Research
```json
{
 "rva": "0x03E90F70",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> void: 143e95d30 calls 141c69ab0(local player info, 1): player state +0xb8 = 1 (has died), which IS_PLAYER_PLAYING treats as not playing; scripts call it after _SET_GAMEPLAY_STATE_MODE(1) on death; between 0x2901 (state 2) and 0x9D9C (state 0)"
}
```

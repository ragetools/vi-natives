---
ns: PLAYER
confidence: rage.tools exe-behaviour
---
## _SET_PLAYER_STATE_PLAYING

```c
// 0x9D9CD2CF2AE9AF0E
void _SET_PLAYER_STATE_PLAYING();
```

## Research
```json
{
 "rva": "0x03E90FB0",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> void: 1459447e0 calls 141c69ab0(local player info, 0): player state +0xb8 = 0, the playing state; scripts call it on respawn after _SET_GAMEPLAY_STATE_MODE(0) and _RESET_PLAYER_TRACKED_ENTITIES; before SET_POLICE_IGNORE_PLAYER"
}
```

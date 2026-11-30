---
ns: PLAYER
aliases: ["GET_IS_USING_ALTERNATE_DRIVEBY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_LOCAL_PLAYER_AIM_ASSIST_MODE

```c
// 0xECFE09382F8125E7
int _GET_LOCAL_PLAYER_AIM_ASSIST_MODE();
```

## Return value

## Research
```json
{
 "rva": "0x044FFA40",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Reads int at offset 0 of the local player input/aim object; always called with GET_LOCAL_PLAYER_GAMEPAD_AIM_STATE and GET_LOCAL_PLAYER_AIM_STATE into one aim-settings struct. Exact noun guessed. | third blind reading agrees: _GET_LOCAL_PLAYER_AIM_ASSIST_MODE"
}
```

---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PLAYER_ACTION_DISPLAY_INDEX

```c
// 0xE7AB508CEB716DB9
void _SET_PLAYER_ACTION_DISPLAY_INDEX(int interaction, int index);
```

## Parameters
* **interaction**:
* **index**:

## Research
```json
{
 "rva": "0x04507150",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(interaction,int) -> FUN_14581d190: class 0xD5CBB7E8 object +0x270 = int, +0x274 = 0; callers guard idx >= 0 after _ADD_INTERACTION_OPTION_FLAG calls; sorts before SET_PLAYER_CAN_LEAVE_PARACHUTE_SMOKE_TRAIL | third blind reading agrees: _SET_PLAYER_ACTION_CALLBACK_INDEX"
}
```

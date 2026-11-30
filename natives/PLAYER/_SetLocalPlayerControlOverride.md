---
ns: PLAYER
aliases: ["_SET_LOCAL_PLAYER_CONTROL"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_LOCAL_PLAYER_CONTROL_OVERRIDE

```c
// 0x6C70E4773327B89A
void _SET_LOCAL_PLAYER_CONTROL_OVERRIDE(Player player, BOOL toggle);
```

## Parameters
* **player**:
* **toggle**:

## Research
```json
{
 "rva": "0x04C16E40",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Stub: empty handler. Called (GET_PLAYER_INDEX(), 0) when the script sets flag 2 in the 0xE77C20FCE7C8AA9F() branch, whose other path calls SET_PLAYER_CONTROL; 0x9C50 is its counterpart. | blind second reading: _SET_LOCAL_PLAYER_STATE_OVERRIDE"
}
```

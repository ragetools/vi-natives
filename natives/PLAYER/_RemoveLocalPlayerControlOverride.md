---
ns: PLAYER
aliases: ["REMOVE_OBJECT_HIGH_DETAIL_MODEL", "_REMOVE_LOCAL_PLAYER_FROM_NETWORK_SESSION"]
confidence: rage.tools exe-ghidra-consensus
---
## _REMOVE_LOCAL_PLAYER_CONTROL_OVERRIDE

```c
// 0x9C50EA5369F459D8
void _REMOVE_LOCAL_PLAYER_CONTROL_OVERRIDE(Player player);
```

## Parameters
* **player**:

## Research
```json
{
 "rva": "0x04C162D0",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Stub: empty handler. Called with GET_PLAYER_INDEX() when the script clears flag 2 in the 0xE77C20FCE7C8AA9F() branch; the counterpart of stub 0x6C70 (player, 0) called when that flag is set. | blind second reading: _REMOVE_LOCAL_PLAYER_STATE_OVERRIDE",
 "scripthook_vi_guess": "REMOVE_OBJECT_HIGH_DETAIL_MODEL",
 "scripthook_vi_confidence": "inferred-medium"
}
```

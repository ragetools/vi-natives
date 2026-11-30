---
ns: PLAYER
aliases: ["_GET_PLAYER_CHOICE_FROM_INDEX"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PLAYER_GROUP_OPTION_FROM_INDEX

```c
// 0xCA41C9B9C49CCCF3
int _GET_PLAYER_GROUP_OPTION_FROM_INDEX(int group, int index);
```

## Parameters
* **group**:
* **index**:

## Return value

## Research
```json
{
 "rva": "0x04500F70",
 "calls": 190,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_144517120 bounds index against group +0xFC and returns child handle +0x248; scripts loop i < _GET_PLAYER_GROUP_NUM_ACTIONS(group) calling it",
 "estimate": "PLAYER::_GET_PLAYER_CHOICE_FROM_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group, index) -> child handle +0x248 after bounds check against +0xFC (FUN_144517120); scripts pass 0; noun unsettled, same bracket as 0xE6BE/0xBBCC"
}
```

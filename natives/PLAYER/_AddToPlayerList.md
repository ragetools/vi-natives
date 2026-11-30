---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _ADD_TO_PLAYER_LIST

```c
// 0xB18B4F1089F9F7DD
void _ADD_TO_PLAYER_LIST(int player, Any key, int value);
```

## Parameters
* **player**:
* **key**:
* **value**:

## Research
```json
{
 "rva": "0x044FC270",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Same path as 0xF7C6 but appends to the list at +0xF8 of the local player record; used in the other branch of the same story000 loop; meaning unread. | blind second reading: _ADD_VALUE_TO_PLAYER_LIST_B"
}
```

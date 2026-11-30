---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _ADD_TO_PLAYER_ALT_LIST

```c
// 0xF7C6A5E3507AB2AC
void _ADD_TO_PLAYER_ALT_LIST(int player, Any key, int value);
```

## Parameters
* **player**:
* **key**:
* **value**:

## Research
```json
{
 "rva": "0x044FC220",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Local player (0x14ab56e38) record: FUN_1428473e0 appends (64-bit key, int) to the growable list at +0x108 if the key is absent; story000 loops an array of {key, int} into it; meaning of the list unread. | blind second reading: _ADD_VALUE_TO_PLAYER_LIST_A"
}
```

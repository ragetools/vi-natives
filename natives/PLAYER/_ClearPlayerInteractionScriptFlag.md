---
ns: PLAYER
aliases: ["_CLEAR_PLAYER_ACTION_SYSTEM_FLAG"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_PLAYER_INTERACTION_SCRIPT_FLAG

```c
// 0xFD4934121AAD0D2C
void _CLEAR_PLAYER_INTERACTION_SCRIPT_FLAG(int flagIndex);
```

## Parameters
* **flagIndex**:

## Research
```json
{
 "rva": "0x044FD400",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Clears bit (index & 31) of word (index >> 5) in a bitset at manager+0x1adc. Called 1 then 0 in cleanup blocks. | third blind reading agrees: _CLEAR_INTERACTION_PLAYER_FLAG"
}
```

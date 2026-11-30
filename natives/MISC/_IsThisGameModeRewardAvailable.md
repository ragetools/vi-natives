---
ns: MISC
aliases: ["_IS_THIS_GAME_MODE_AVAILABLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_THIS_GAME_MODE_REWARD_AVAILABLE

```c
// 0xDF219CE5868C4DD8
BOOL _IS_THIS_GAME_MODE_REWARD_AVAILABLE(Hash gameMode, BOOL p1);
```

## Parameters
* **gameMode**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0F200",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "scans 0x90-byte game mode records of DAT_14aae3b70 (+0x24/+0x28) for the hash (8 when absent) and asks 1429314e0 for a status; gamemodes.cs uses it in place of _SC_INBOX_MESSAGE_HAS_REWARD when no inbox guid | third blind reading agrees: _IS_THIS_GAME_MODE_REWARD_AVAILABLE"
}
```

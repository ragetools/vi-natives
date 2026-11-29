---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_GAME_MODE_PLAYER_CHARACTERS

```c
// 0xA411D12C1B516328
Entity _GET_CURRENT_GAME_MODE_PLAYER_CHARACTERS();
```

## Return value

## Research
```json
{
 "rva": "0x03C09240",
 "calls": 28,
 "arg_cells": 0,
 "return_cells": 2,
 "evidence": "() -> 143c313a0: array view of DAT_14aae3b70 +0xf0 (4-byte entries); scripts map each hash with 0xCFF4391AEED220A9 (hash -> perschar) and test _IS_PED_ACTIVE on its ped. Same singleton as A35D"
}
```

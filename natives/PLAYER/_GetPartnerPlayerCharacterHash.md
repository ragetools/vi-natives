---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_PARTNER_PLAYER_CHARACTER_HASH

```c
// 0xD619914E19AA62DD
int _GET_PARTNER_PLAYER_CHARACTER_HASH();
```

## Return value

## Research
```json
{
 "rva": "0x045009E0",
 "calls": 1156,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> int: FUN_1445174b0 returns player manager DAT_14a94b7a8+0x138, which 0xABFD1F42 sets to the first character hash in a list that is not 0x6BB683FC(GET_PLAYER_INDEX()) (the current character); scripts feed it to 0x0CDE8ACB (character hash -> player id) and then 0x35AC71F2 to get the partner entity"
}
```

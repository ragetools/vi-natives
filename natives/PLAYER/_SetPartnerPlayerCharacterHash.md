---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_PARTNER_PLAYER_CHARACTER_HASH

```c
// 0xABFD1F427D5D3214
void _SET_PARTNER_PLAYER_CHARACTER_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506F50",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(characterHash) -> writes player manager DAT_14a94b7a8 +0x138, which _GET_PARTNER_PLAYER_CHARACTER_HASH (0xD619914E19AA62DD) returns (MAPS); story scripts reset it with 0x9A6A856B(0)"
}
```

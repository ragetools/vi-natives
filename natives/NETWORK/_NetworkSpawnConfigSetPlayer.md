---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_SET_PLAYER

```c
// 0x6C9D7ED984C00D2E
void _NETWORK_SPAWN_CONFIG_SET_PLAYER(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15A60",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(player) -> 1404b0330 gives the local player ped for 0 (null otherwise), then 143243af0 reads that ped's size (+0x928 -> +0x28) into the config; the script passes its player byte when != 255, else 0x086F with an item"
}
```

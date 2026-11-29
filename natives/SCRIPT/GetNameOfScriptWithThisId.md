---
ns: SCRIPT
aliases: ["_GET_HASH_OF_THREAD"]
confidence: rage.tools exe-behaviour+list-medium
---
## GET_NAME_OF_SCRIPT_WITH_THIS_ID

```c
// 0xCA4D7C2F8DB34762
unsigned int GET_NAME_OF_SCRIPT_WITH_THIS_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445E410",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(thread id) -> hash: 145e52510 maps the id to the thread (+0x348, 144f61f30) and returns +0x2b8, the script name hash GET_HASH_OF_THIS_SCRIPT_NAME reads (1420f36c0), 0 for a dying thread (state +0x344 4..7); GTA V's name, a hash for the string as VI does; RDR's GET_HASH_OF_THREAD fits the code but sorts before GET_IDEAL_PLAYER_SWITCH_TYPE"
}
```

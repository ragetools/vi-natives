---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _SET_ACTIVE_PERSCHAR_OUTFIT_HASH

```c
// 0xD6F4C201E1AFE58E
void _SET_ACTIVE_PERSCHAR_OUTFIT_HASH(int p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E8FDA0",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(perschar hash, outfit hash, bool): FUN_142771980 binary-searches the perschar table DAT_1478aba10 (0x948) and stores the hash at +0x24 when bool else +0x20 (FUN_142771c40 first unless 0x3DB5F65A), then refreshes the spawned ped; exactly the two fields _GET_ACTIVE_PERSCHAR_OUTFIT_HASH (0x191B, perschar, bool) reads; literals player_jason/player_lucia; between RETAIN_ENTITY_IN_INTERIOR and SET_ALL_"
}
```

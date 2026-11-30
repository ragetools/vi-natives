---
ns: MOBILE
confidence: rage.tools estimate low
---
## _CAN_PED_EXIT_ITEM_INTERACTION

```c
// 0x954E99E9B5AD21EC
BOOL _CAN_PED_EXIT_ITEM_INTERACTION(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C12600",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MOBILE::_CAN_PED_EXIT_ITEM_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> the item-interaction task (144f3e9a0(ped,0,-1), task 0x162) byte +0xa88; gamemodes tests it with 0x6B35 on PLAYER_PED_ID before 0x9D11 and reading the cell-cam index/count pair 0x94DE/0xED52."
}
```

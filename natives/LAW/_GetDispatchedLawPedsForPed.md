---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_DISPATCHED_LAW_PEDS_FOR_PED

```c
// 0x81699B9B6375D40C
void _GET_DISPATCHED_LAW_PEDS_FOR_PED(Ped p0, int itemset);
```

## Parameters
* **p0**:
* **itemset**:

## Research
```json
{
 "rva": "0x03E85290",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves ped, walks a global 0x6d-slot array (0x149999c80) of records whose target handle (+0x2a78) is the ped, adds their peds to the itemset (up to 0x6e). Scripts pass PLAYER_PED_ID and a new itemset, read peds via _GET_ENTITY_FROM_ITEM. | third blind reading agrees: _GET_DISPATCHED_PEDS_TARGETING_PED"
}
```

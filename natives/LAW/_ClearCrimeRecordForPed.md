---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_CRIME_RECORD_FOR_PED

```c
// 0xDE5E897C76041647
void _CLEAR_CRIME_RECORD_FOR_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E82FA0",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(CPed, bool): FUN_143eb8810 takes the ped law component FUN_1420a0320 (sibling 0x0E31 reads its default jurisdiction +0xcc00) and calls vfunc +8 on member +0x15e0 when true, +0x1460 when false; scripts call it beside CLEAR_PLAYER_WANTED_LEVEL; bracket CLEAR_AREA.._CLEAR_ITEMSET"
}
```

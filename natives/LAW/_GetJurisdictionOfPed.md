---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _GET_JURISDICTION_OF_PED

```c
// 0xDF23DD34C99FFEF8
unsigned int _GET_JURISDICTION_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E861F0",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> 1420a1780 -> 14131b190(ped,0): ped law component 144f68b80, cached jurisdiction +0xccd0 (default +0xcc00 as in the law records); its result keys 0x2854's script-area lookup; fits GET_ITEMSET_SIZE..GET_KEY_FOR_ENTITY_IN_ROOM"
}
```

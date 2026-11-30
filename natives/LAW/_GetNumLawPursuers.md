---
ns: LAW
aliases: ["_GET_NOTORIETY_STATE_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_NUM_LAW_PURSUERS

```c
// 0x6CD3654A4EA32D06
int _GET_NUM_LAW_PURSUERS(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E868C0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Wanted-score byte at +0x5dd9 for the ped; scripts test >0 or in-combat and scale a timer by max(1,value). | third blind reading agrees: _GET_NUM_ACTIVE_LAW_PURSUERS_FOR_PED"
}
```

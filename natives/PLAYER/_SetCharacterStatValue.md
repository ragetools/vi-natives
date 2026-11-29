---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_CHARACTER_STAT_VALUE

```c
// 0xC9441974E6FA0BD7
void _SET_CHARACTER_STAT_VALUE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF8730",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144c03dc0: player record by character id (141b36c20) +0xa8, 145cd0d30 writes int[index] (index <= 0x24) then notifies; the setter of 5BEA; scripts write stats 14 and 29"
}
```

---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_CHARACTER_STAT_VALUE

```c
// 0x5BEA2E0B99571F5A
int _GET_CHARACTER_STAT_VALUE(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF3C60",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "144c08fc0: player manager record by character id (141b36c20, DAT_14a94b7a8) +0xa8 int[37] indexed by arg1 (<0x25, 145ebd4c0); setter is C944 (same array, 145cd0d30); scripts pass \"jason\"/\"lucia\" or _GET_CURRENT_PLAYER_ID and stats 0/1/3 whose maxima are 30/31/33, values /100 as percentages; the noun \"stat\" is a guess"
}
```

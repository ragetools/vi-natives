---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_COUNT_OF_PEDS_IN_LIST

```c
// 0xBCC17A4FCD6A1581
int _TAG_GET_COUNT_OF_PEDS_IN_LIST(unsigned int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044665C0",
 "calls": 224,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "1444770f0: record = 1417b9080(list hash), requires record type 0x34d90761 = joaat('ped'); for each member tag 144471150 -> 144471370 counts it when the entity exists and, when arg2 is set, is not dead (143ce1050 ^ 1); arg1 is passed down unused"
}
```

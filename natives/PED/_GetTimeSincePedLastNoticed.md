---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _GET_TIME_SINCE_PED_LAST_NOTICED

```c
// 0x722A762503ED00B8
int _GET_TIME_SINCE_PED_LAST_NOTICED(Ped p0, BOOL slot);
```

## Parameters
* **p0**:
* **slot**:

## Return value

## Research
```json
{
 "rva": "0x04BCEAC0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, bool slot) -> ped intelligence +0x1298 + slot*4 timestamp, returns frame time (DAT_14abbef40) minus it = elapsed ms; called with 0 in coastguardsnifferdog beside _IS_PED_INVESTIGATING and dispute checks; noun guessed | blind second reading: _GET_TIME_SINCE_PED_LAST_HIT"
}
```

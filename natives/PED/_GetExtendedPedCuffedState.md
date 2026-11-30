---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _GET_EXTENDED_PED_CUFFED_STATE

```c
// 0x165C0B56704F11C7
BOOL _GET_EXTENDED_PED_CUFFED_STATE(Ped p0, BOOL alternate);
```

## Parameters
* **p0**:
* **alternate**:

## Return value

## Research
```json
{
 "rva": "0x04BCACA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "false -> bit 3 of comp FUN_144eda820 +0x10, true -> byte +8 of comp FUN_1450f21c0 +0x30; script: !IS_PED_CUFFED(p) || !this(p, 0) | blind second reading: _GET_CUFFED_STATE_FOR_PED"
}
```

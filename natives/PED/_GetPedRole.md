---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_ROLE

```c
// 0xD2089D29DD0ED348
Hash _GET_PED_ROLE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD700",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns u32 +0x168 of the ped component shared with NUM_CRIMES_SUPPRESSED/_IS_FRIENDLY_WITH_PED, else a default from a sorted global table; scripts pass it straight to 0x5342057DE5A227FD(ped, value) to advance a decorator state. Noun a guess. | third blind reading agrees: _GET_PED_ROLE_HASH"
}
```

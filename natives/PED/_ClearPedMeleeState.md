---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_PED_MELEE_STATE

```c
// 0xF2E666008D26ABD8
void _CLEAR_PED_MELEE_STATE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8190",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped): melee component int +0xF86C = 0; arcadegamesurvivor calls it in a cleanup with the melee and target action flag clears | blind second reading: _CLEAR_PED_MELEE_STYLE_STATE"
}
```

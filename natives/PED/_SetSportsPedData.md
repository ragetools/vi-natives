---
ns: PED
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_SPORTS_PED_DATA

```c
// 0x96FB48A4A6113751
void _SET_SPORTS_PED_DATA(Ped p0, Any* data);
```

## Parameters
* **p0**:
* **data**:

## Research
```json
{
 "rva": "0x04A91390",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, struct*): gets/adds the ped component shared with _SET_SPORTS_PED_FLAG, resets its block at +0x1f0 (the routine _SET_SPORTS_PED_FLAG uses) and copies the struct (byte, entity refs, floats, vector) into it; minigolf and basketball callers | adjudicated (A)"
}
```

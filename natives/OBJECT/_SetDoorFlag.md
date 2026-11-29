---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _SET_DOOR_FLAG

```c
// 0xE7B4FE10ADC1E3B8
void _SET_DOOR_FLAG(Any p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD6D50",
 "calls": 1179,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "door lookup, FUN_1430aa990(&data, flagBit, bool) builds {mask,values} for one flag (0x10->bit0, 0x20->bit1, 0x100->bit2...), then FUN_14135feb0(door,4,&data,1); 1179 calls (door, flag, bool); CFF9 is the multi-flag form"
}
```

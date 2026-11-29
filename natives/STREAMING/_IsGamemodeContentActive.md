---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _IS_GAMEMODE_CONTENT_ACTIVE

```c
// 0x7A6B9C85D0AEC247
BOOL _IS_GAMEMODE_CONTENT_ACTIVE(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C19F20",
 "calls": 242,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "no bracket (block 0x3c18650-0x3c1aba0 holds no named handler); helper 0x143c1e3a0: bool arg -> 0x14130f520 state map, else entry=0x141580b20(pack,item) (table 0x14ab5d190, +0x28 pack, +0x40 item) and +0x1b8!=0 && +0x148!=0; scripts test it before 0x7191 with (0x54C15720 americasstory000, 0x0D79596B general_optimization_csc_eco_whale_stealtruckwhalein, 0)"
}
```

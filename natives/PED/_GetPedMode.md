---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _GET_PED_MODE

```c
// 0xC70D608404473FE8
int _GET_PED_MODE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD3C0",
 "calls": 177,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns int +0x14 of the motion component (shared with IS_PED_WALKING/RUNNING); scripts reset it with 0xD1E1C64DF6DEA04F(ped,0,0) when it is 1 and test != 1 before walking checks. Sorts before GET_PED_MONEY, so not MOVE_/MOTION_. | blind second reading: _GET_PED_MODE"
}
```

---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DAMAGE_TYPE_IMMUNITY

```c
// 0xE25769A7AD5DB275
void _SET_DAMAGE_TYPE_IMMUNITY(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD6160",
 "calls": 41,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DAMAGE_TYPE_IMMUNITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,int,bool): same per-damage-type table, sets bit1 of +0xe8+type*0xc (FUN_143ba43c0); FUN_1426d0970 checks bit0 on the first entity and bit1 on the second (the hit ped) and returns blocked; siblings 0x2C55 (bit0), 0xBB57 (bit2), 0x3E81 (float +0xe4) follow it in the same run and must sort after this name; the side of the check rests on one caller"
}
```

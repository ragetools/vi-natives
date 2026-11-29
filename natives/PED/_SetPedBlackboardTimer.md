---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_BLACKBOARD_TIMER

```c
// 0xA65DE3A60F3447F0
void _SET_PED_BLACKBOARD_TIMER(Entity p0, int p1, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD7D80",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(ped,hash,int ms,bool unused): FUN_144be2030 -> blackboard owner component FUN_144e6ea40 -> FUN_14399f190(comp, 2, &hash, ms) keeps a (hash, start time DAT_14abbef40, duration) list (+0x4300 for type 2); the getter 0x4DDFB6DC7BD01457 (after GET_PED_BLACKBOARD_SCRIPT_INT) reads key|2<<32 from the same store via FUN_1401ff510 and returns seconds*1000, and scripts call this only when that getter retu"
}
```

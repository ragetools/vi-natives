---
ns: MAP
confidence: rage.tools exe-behaviour-medium
---
## _SET_RADAR_CONFIG_TYPE

```c
// 0x6E0415B22141DB98
void _SET_RADAR_CONFIG_TYPE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3B40",
 "calls": 27,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash) -> FUN_1444ed990: radar singleton DAT_1474fc260; FUN_1422ddd10 binary-searches its sorted 0x48-byte table (+0x48, count +0x50) for the hash and stores the entry as current (+0x498); scripts restore \"city\" (0xEEC15169) at cleanup; RDR2 unofficial _SET_RADAR_CONFIG_TYPE (2 args there); sorts between SET_PED_DESIRED_MOVE_BLEND_RATIO and SET_SEQUENCE_TO_REPEAT"
}
```

---
ns: PED
aliases: ["_REMOVE_PED_FROM_ALL_AUDIO_GROUPS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _REMOVE_MEMBER_FROM_AI_GROUPS

```c
// 0x9F1FFE9FE0A16300
void _REMOVE_MEMBER_FROM_AI_GROUPS(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF7E70",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "walks pool 14aa552d8 and, for each live group whose member list holds the ped, calls 142d45ff0(group, ped, 1, flag), the removal _REMOVE_MEMBER_FROM_AI_GROUP uses; scripts pass tagged peds and 1 | adjudicated (A)"
}
```

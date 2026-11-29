---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _IS_WEAPON_A_LONGARM

```c
// 0xDCA728E5A6798C28
BOOL _IS_WEAPON_A_LONGARM(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8AE90",
 "calls": 139,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "weapon info FUN_1411ffe60: gun (+0x348 bit4 or +0x34C bit5) and +0x348 bit10; shipped _IS_WEAPON_TWO_HANDED tests (flags & 0x410) == 0x410 and _IS_WEAPON_ONE_HANDED (flags & 0x410) == 0x10, so bit10 is two-handed and this is a two-handed gun; the next handler 0x0F57373710CB6546 returns gun && !bit10 (shortarm, the word of shipped GET_BEST_PED_SHORTARM_GUID); IS_WEAPON_A_LONGARM < IS_WEAPON_A_SHORT"
}
```

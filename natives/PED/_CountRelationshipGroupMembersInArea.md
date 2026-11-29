---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _COUNT_RELATIONSHIP_GROUP_MEMBERS_IN_AREA

```c
// 0x620D66EB6419777A
int _COUNT_RELATIONSHIP_GROUP_MEMBERS_IN_AREA(int p0, Vector3 p1, float p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BC8B40",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(group, pos, radius, bool) -> int: FUN_141b7e7e0 finds the group in DAT_14a9e9058 (the relationship-group map 0xC7365979F2453563's helper uses), FUN_141b7e840 counts members (list +0xa0 stride 0x18, count byte +0x199bc) within radius (<=0 = any), the bool excluding members with state bit 2 (FUN_144fdf3e0 +0x2c); scripts pass the same int as 0xC736 and compare >= 1; real bracket is CLONE_PED..CREAT"
}
```

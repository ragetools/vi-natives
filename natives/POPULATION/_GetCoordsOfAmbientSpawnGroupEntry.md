---
ns: POPULATION
confidence: rage.tools exe-behaviour-medium
---
## _GET_COORDS_OF_AMBIENT_SPAWN_GROUP_ENTRY

```c
// 0x86E980AF00D63A34
Vector3 _GET_COORDS_OF_AMBIENT_SPAWN_GROUP_ENTRY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FEDC0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "(group, item, entry) -> vec3: FUN_144519e30: entry position (item+8 + entry*0x1C, +0xC/+0x10), else the item vfunc +0x38 position when entry is -1, else the group centre (+0x70) when item is -1; robbergetvehicle calls (g,-1,-1) then (g,item,entry) and sends the player there; sorts after 0x1F6B"
}
```

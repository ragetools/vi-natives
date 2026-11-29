---
ns: POPULATION
confidence: rage.tools exe-behaviour-medium
---
## _FIND_AMBIENT_SPAWN_GROUP_ENTRY_AT_COORDS

```c
// 0xA329CEFA3BB3FA7B
int _FIND_AMBIENT_SPAWN_GROUP_ENTRY_AT_COORDS(Vector3 p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FE870",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(vec3, group, item) -> entry index or -1: FUN_14451a090 checks DAT_14a951d08[group] and its item, then calls the item vfunc +0x28 (with the coords); scripts chain 0x86E9(group,-1,-1) -> 0xA3C8 (item at coords) -> this -> 0x86E9(group,item,entry) -> 0x9873; between 0xE8A7 and 0xA3C8 (_FIND_AMBIENT_SPAWN_GROUP_AT_COORDS / _ITEM_AT_COORDS estimates), ENTRY < ITEM keeps address order"
}
```

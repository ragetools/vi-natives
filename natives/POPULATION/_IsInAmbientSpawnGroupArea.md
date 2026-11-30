---
ns: POPULATION
aliases: ["_IS_IN_RANGE_OF_PATH_LINK"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_IN_AMBIENT_SPAWN_GROUP_AREA

```c
// 0xE05F82BA56E21D23
BOOL _IS_IN_AMBIENT_SPAWN_GROUP_AREA(Vector3 coords, BOOL p1);
```

## Parameters
* **coords**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502D30",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_1454ada80 buckets coords.y +-300 and walks the DAT_14a951d08 groups (flag +0xbc&1), testing each with 0x145206b00, shared with _CLEAR_AMBIENT_SPAWN_GROUP_AT_COORDS; scripts use it as the alternative to a valid road node | third blind reading agrees: _IS_COORD_IN_AMBIENT_SPAWN_GROUP"
}
```

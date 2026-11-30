---
ns: POPULATION
confidence: rage.tools exe-behaviour-medium
---
## _FIND_AMBIENT_SPAWN_GROUP_OF_VEHICLE

```c
// 0xEAF13A1328424614
BOOL _FIND_AMBIENT_SPAWN_GROUP_OF_VEHICLE(Vehicle p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FE940",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(vehicle, &group) -> bool: FUN_14451a030 resolves CVehicle (FUN_140d35050), out = -1, FUN_1430fd270 locates the group containing the vehicle position (+0x70, cached per vehicle id +0x9C); robbergetvehicle feeds the out index to 0x86E9 / 0xA3C8; sorts after 0xA3C8 and before 0x521C"
}
```

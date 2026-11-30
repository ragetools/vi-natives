---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _ARE_ALL_VEHICLE_PARTS_INTACT_IN_GROUP

```c
// 0x79CE36F6A8616FA2
BOOL _ARE_ALL_VEHICLE_PARTS_INTACT_IN_GROUP(Vehicle p0, Hash group);
```

## Parameters
* **p0**:
* **group**:

## Return value

## Research
```json
{
 "rva": "0x04A7EA70",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(vehicle, hash) -> bool: vehicle component (shared with IS_VEHICLE_SIREN_ON) finds the group by hash (143d1ddc0) and checks every part in it (143d40950); gamemodes calls it after 0xFC9D(veh, hash) returns true, with 0x4D64/0x67AB; noun guessed | third blind reading agrees: _ARE_ALL_VEHICLE_PARTS_OF_TYPE_INTACT"
}
```

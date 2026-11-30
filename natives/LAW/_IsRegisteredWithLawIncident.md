---
ns: LAW
aliases: ["_IS_GUARD_PED_INVESTIGATING"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _IS_REGISTERED_WITH_LAW_INCIDENT

```c
// 0xC0B8505228BC3BD6
BOOL _IS_REGISTERED_WITH_LAW_INCIDENT(Ped p0, BOOL checkGroupFlag);
```

## Parameters
* **p0**:
* **checkGroupFlag**:

## Return value

## Research
```json
{
 "rva": "0x04BD2150",
 "calls": 160,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "With the flag, true on bit +0x2c&8 of a relationship component; else scans the four active law incident slots (active byte, entity list +0x6180) for the ped. Scripts use it beside _IS_PED_INVESTIGATING as _IS_GUARD_PED_INVESTIGATING. | adjudicated (A)"
}
```

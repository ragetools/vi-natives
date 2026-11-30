---
ns: VEHICLE
aliases: ["_SET_VEHICLE_PART_GROUP_STATE_FLAG"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VEHICLE_PARAMETER_TO_DEFAULT

```c
// 0xD525D75318B2353C
BOOL _SET_VEHICLE_PARAMETER_TO_DEFAULT(Vehicle p0, Hash partHash, Hash parameterHash);
```

## Parameters
* **p0**:
* **partHash**:
* **parameterHash**:

## Return value

## Research
```json
{
 "rva": "0x02B791F0",
 "calls": 32,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "looks up the part (or 0 = all) and the parameter hash in table 0x14a020cb0, applies it and returns found; scripts call it before _SET_VEHICLE_PART_PARAMETER on the same hash | blind second reading: _SET_VEHICLE_PART_PARAMETER_DEFAULT"
}
```

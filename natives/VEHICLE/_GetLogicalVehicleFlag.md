---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_LOGICAL_VEHICLE_FLAG

```c
// 0x4D649D5A69C1BD17
BOOL _GET_LOGICAL_VEHICLE_FLAG(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A83F10",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_LOGICAL_VEHICLE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle ECS component 0x1C (144e9dbe0); 1410dbda0 maps the hash to a slot (14006bee0) and tests a bitset at +0x28; gamemodes reads it with 0x79CE36F6 and 0x67AB7A08 into one struct."
}
```

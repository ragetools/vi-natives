---
ns: PED
aliases: ["_FSM_GET_PED_RESPONSE_STATE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_ACTIVE_PED_BEHAVIOUR_HASH

```c
// 0x2242CB248FB41555
int _GET_ACTIVE_PED_BEHAVIOUR_HASH(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCA3D0",
 "calls": 77,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns a hash read from a ped sub-component (default constant if none); scripts compare it to a fixed hash before acting on persistent character peds. | third blind reading agrees: _GET_ACTIVE_PED_RESPONSE_HASH"
}
```

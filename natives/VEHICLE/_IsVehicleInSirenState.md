---
ns: VEHICLE
aliases: ["_IS_VEHICLE_INDICATOR_ON"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_VEHICLE_IN_SIREN_STATE

```c
// 0x72108D977846C5D0
BOOL _IS_VEHICLE_IN_SIREN_STATE(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x04A8A280",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Uses the data struct shared with IS_VEHICLE_SIREN_ON and tests a bit selected by one of two hashes depending on toggle. | third blind reading agrees: _IS_VEHICLE_IN_STATE"
}
```

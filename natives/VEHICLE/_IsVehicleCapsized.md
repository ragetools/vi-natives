---
ns: VEHICLE
aliases: ["_IS_VEHICLE_CARRIED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_VEHICLE_CAPSIZED

```c
// 0x3C78FFBE0EB10A9B
BOOL _IS_VEHICLE_CAPSIZED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89EC0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns a flag byte (+0xa0) of the same boat data struct; used with !IS_ENTITY_IN_WATER in a vehicle recovery condition. | third blind reading agrees: _IS_VEHICLE_CAPSIZED"
}
```

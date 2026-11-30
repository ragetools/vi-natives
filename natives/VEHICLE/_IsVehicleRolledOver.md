---
ns: VEHICLE
aliases: ["_IS_VEHICLE_RENDERED_INOPERABLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_VEHICLE_ROLLED_OVER

```c
// 0xE8C4A6C5DC9806C9
BOOL _IS_VEHICLE_ROLLED_OVER(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A600",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Gated by an engine check then reads a vehicle-data result; getaway scripts test !this and a second stuck-state native after IS_VEHICLE_DRIVEABLE. | third blind reading agrees: _IS_VEHICLE_ROLLED_OVER"
}
```

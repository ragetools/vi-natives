---
ns: PLAYER
aliases: ["_SET_VEHICLE_SUPPRESSED_LIST"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_TYPES_SUPPRESSED

```c
// 0x6A9862855B3B2CB4
void _SET_VEHICLE_TYPES_SUPPRESSED(Any* vehicleTypes);
```

## Parameters
* **vehicleTypes**:

## Research
```json
{
 "rva": "0x04509010",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Copies a script int array into a heap list and hands it to FUN_143108c80(count,list). Null or empty clears the global list. Scripts pass {helicopter, plane} once at mission start. Whether the types are suppressed or allowed is a guess. | third blind reading agrees: _SET_VEHICLE_TYPES_SUPPRESSED_FOR_PLAYER"
}
```

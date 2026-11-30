---
ns: VEHICLE
aliases: ["_ADD_ATTACHMENT_CHECK_FOR_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ADD_PART_DAMAGE_CALLBACK_TO_VEHICLE

```c
// 0xE620810A20AB3B7E
void _ADD_PART_DAMAGE_CALLBACK_TO_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7E430",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "144abdfb0: if the vehicle passes 0x7D72's check, 140fdd450 allocates a 0x108 callback record (FUN_143884af0) and appends it to list +0x3b8 of component 144db7a10; called once after many _DISABLE_VEHICLE_PART_BREAKING; 'part damage' guessed | third blind reading agrees: _ADD_VEHICLE_PART_DETACH_CALLBACK"
}
```

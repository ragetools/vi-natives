---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _GET_MOD_ITEMS_IN_SLOT_ON_VEHICLE

```c
// 0xE51D7285C47A12D1
void _GET_MOD_ITEMS_IN_SLOT_ON_VEHICLE(Vehicle p0, Hash slot, Any* outItems);
```

## Parameters
* **p0**:
* **slot**:
* **outItems**:

## Research
```json
{
 "rva": "0x04A84490",
 "calls": 10,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "143817190(ecs id, slot): component 0x1E item keys looked up in vehicle item table DAT_14a922f20, those whose slot list holds the slot hash returned as a script array; called with 'engine' and a slot hash. | blind second reading: _GET_VEHICLE_MOD_ITEMS_FOR_SLOT"
}
```

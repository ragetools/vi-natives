---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _GET_MOD_ITEMS_FOR_SLOT

```c
// 0x0E0FD900737C79F8
void _GET_MOD_ITEMS_FOR_SLOT(Vehicle p0, Hash slot, Any filter, Any* outItems);
```

## Parameters
* **p0**:
* **slot**:
* **filter**:
* **outItems**:

## Research
```json
{
 "rva": "0x04A84430",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Fills a script array via 143817a10 for a vehicle and slot hash ('engine'); a script calls it instead of 0xE51D7285 (same arguments without the filter) when a filter object is present. | blind second reading: _GET_VEHICLE_MOD_ITEMS_FOR_SLOT_WITH_FILTER"
}
```

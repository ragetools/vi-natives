---
ns: VEHICLE
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_MOD_ITEMS_ON_VEHICLE

```c
// 0xA94B764BC661FD57
void _GET_MOD_ITEMS_ON_VEHICLE(Vehicle p0, Any* outItems);
```

## Parameters
* **p0**:
* **outItems**:

## Research
```json
{
 "rva": "0x04A844F0",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Vehicle component 0x1E (the fitted-item list _GET_MOD_ITEMS_IN_SLOT_ON_VEHICLE filters): pushes each entry's +0x20 item key into a script array; mechanic and showroom scripts iterate it. Slot-less sibling of 0xE51D7285. | adjudicated (A)"
}
```

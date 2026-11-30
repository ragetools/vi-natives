---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-signature-differs
---
## SET_VEHICLE_SEARCHLIGHT

```c
// 0x656F4E4D7BF52DB0
void SET_VEHICLE_SEARCHLIGHT(Vehicle p0, BOOL p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A944E0",
 "calls": 110,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "raised: FUN_144a9c690 adds vehicle component 0x30031 (the gadget list: +0x58 array, count +0xc4, vfunc+0x40 type 1 single / 9 group) and FUN_1443c0670(veh,1,toggle,p2,..,p3); for each gadget FUN_140b26d30(gadget entity+0x9c, toggle) switches that gadget entity's reason-bitset component (slot 0x1c, reason 3 player / 5 otherwise) on or off, p2 -> gadget+0xe5, p3 -> gadget+0xe6; 0xA7EA74E43F9AD851 wr"
}
```

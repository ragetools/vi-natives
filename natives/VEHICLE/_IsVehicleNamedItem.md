---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _IS_VEHICLE_NAMED_ITEM

```c
// 0xC6283BF84E39FF5B
BOOL _IS_VEHICLE_NAMED_ITEM(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A360",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "True if the vehicle has the component at descriptor slot 0x428 (144f60190) or its model (archetype +0x60) is in item table DAT_14a922f30 with +0x19==1 and +0x44 != 0; scripts then call _GET_CURRENT_VEHICLE_ITEM. | blind second reading: _IS_VEHICLE_NAMED_ITEM_PRESENT"
}
```

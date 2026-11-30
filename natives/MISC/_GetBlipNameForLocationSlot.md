---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_BLIP_NAME_FOR_LOCATION_SLOT

```c
// 0xBCB25652C4E6398B
Hash _GET_BLIP_NAME_FOR_LOCATION_SLOT(int location, int slot);
```

## Parameters
* **location**:
* **slot**:

## Return value

## Research
```json
{
 "rva": "0x03CD0B10",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Location record (FUN_142f04fe0) slot array +0x50 (0x40 stride, count +0x4C) field +0x38; result passed on as a blip name hash. | blind second reading: _GET_BLIP_LOCATION_SLOT_LABEL"
}
```

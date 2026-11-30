---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_STATUS_OF_PHOTO_SLOT_OPERATION

```c
// 0x9608BA7361EBD265
Hash _GET_STATUS_OF_PHOTO_SLOT_OPERATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C171D0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_STATUS_OF_PHOTO_SLOT_OPERATION",
 "estimate_confidence": "low",
 "estimate_evidence": "143c22850: 1 while an operation of kind 9 is queued for the slot in the photo request queue (1428be080), else 2 if the slot is in the photo table, else 0; scripts switch on 0/2"
}
```

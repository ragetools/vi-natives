---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _IS_TRAILER_ATTACHED

```c
// 0x1595C752D7F33290
BOOL _IS_TRAILER_ATTACHED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89A80",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Attachment component 144dc3fe0 (shared with ATTACH_VEHICLE_TO_TRAILER/TOW_TRUCK) parent field +0x40 != 0; scripts skip a vehicle that is attached to a trailer, in water, 0x3C78 or this; between IS_THIS_MODEL_A_TRAIN and IS_TURRET_SEAT. | blind second reading: _IS_TRAILER_ATTACHED_TO_BOAT"
}
```

---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_STATUS_OF_PHOTO_SLOT_OPERATION

```c
// 0x9608BA7361EBD265
unsigned int _GET_STATUS_OF_PHOTO_SLOT_OPERATION(int p0);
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
 "estimate_evidence": "confidence:low: (slot) -> 1428c0e40: 1 while an operation of kind 9 is queued for the slot (1428be080(9, slot)), else 2 when 1428bddd0(slot) holds, else 0; module 1428bxxxx/1428c0xxx is the photo gallery one (QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_PHOTOS -> 1428c0e70); called after 0x3F61A01D97F4E87F(slot) succeeds; the address order (after _START_SCRIPTED_GPS_ROUTE, before STOP_BINK_MOVIE) argu"
}
```

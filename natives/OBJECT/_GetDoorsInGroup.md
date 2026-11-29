---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_DOORS_IN_GROUP

```c
// 0x19C74A0B460288D6
Any _GET_DOORS_IN_GROUP(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1C70",
 "calls": 57,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_DOORS_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> script array of 64-bit: FUN_143ce28b0 looks the hash up in map DAT_147c228a8/b0 (beside door map DAT_147c22890) and copies its 8-byte entries into a new array (FUN_140aeb590), empty array when missing; literal hashes 0xB862A0FA, 0xDA20687A; used beside IS_DOOR_CLOSED; the entries being door ids rests on the neighbouring map and the bracket after the door getters"
}
```

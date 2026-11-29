---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_TRACKED_DATA_RECORD

```c
// 0x0E602F844822A017
unsigned int _REGISTER_TRACKED_DATA_RECORD(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04505310",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_REGISTER_TRACKED_DATA_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct*) -> id: FUN_145a7d590 builds the kind-4 entity descriptor from struct f_0 plus its fields and creates a record in DAT_149e44d98 (0x130-byte records); the id is enabled by 0x8D54 (_SET_DATA_RECORD_ENABLED), polled by 0xDAE6089F, matched by 0xEA6D and freed by 0x4A921D62; noun follows _SET_DATA_RECORD_ENABLED; between _REGISTER_STANDALONE_INTERACTION and 0x33E6"
}
```

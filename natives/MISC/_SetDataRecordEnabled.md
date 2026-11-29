---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_DATA_RECORD_ENABLED

```c
// 0x8D5494F147225499
void _SET_DATA_RECORD_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506350",
 "calls": 120,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_DATA_RECORD_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, bool): FUN_145cd0650 binary-searches DAT_149e44d98 (0x130-byte records, lock DAT_1478afb28) for the id and writes the bool at +0x94; the id is created by 0x0E602F844822A017(&struct), polled by 0xDAE6089F (1/2 = done) and freed by 0x4A921D62; subsystem still unidentified; renamed only to sort before SET_DRIVE_ARTICULATED_JOINT"
}
```

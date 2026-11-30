---
ns: MISC
aliases: ["_GET_NUM_DATA_ENTRIES_IN_SET"]
confidence: rage.tools estimate low
---
## _GET_NUM_LOCATION_LINKED_IDS

```c
// 0xE0746C9CC3C338A1
int _GET_NUM_LOCATION_LINKED_IDS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x045007A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUM_LOCATION_LINKED_IDS",
 "estimate_confidence": "low",
 "estimate_evidence": "twin of 0x9385 in registry DAT_149e25720 via FUN_142b31c40 (second sub-record), returns +4 count; shared.cs bounds the index passed to 0x65C66DBA6C3C6A4B with it"
}
```

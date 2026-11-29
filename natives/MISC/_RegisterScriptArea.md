---
ns: MISC
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPT_AREA

```c
// 0x22AC0B6AFDE085CC
BOOL _REGISTER_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C106B0",
 "calls": 102,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_REGISTER_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1458bbb00 -> FUN_141bd20b0 appends to a unique list at DAT_1492c7410+0xB0; that manager also holds a hash-sorted 0x70-byte table used by the helper of _SET_EVENT_TRACKER_FOR_PED, so the list's purpose is unclear; ids come from 2C02 / 07DF (script areas)"
}
```

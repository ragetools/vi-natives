---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PERSCHAR_FREEZE_SCHEDULE

```c
// 0xFDDFBFA4BF97F79E
void _PERSCHAR_FREEZE_SCHEDULE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD33C0",
 "calls": 44,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PERSCHAR_FREEZE_SCHEDULE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle -> FUN_14594aff0: resolver FUN_140445600, object +0x28 -> FUN_14594b020: +0x41 = 1 and +0x44 = +0x10 (snapshots the current entry); 0x2C6092785D4E7007 clears +0x41; scripts call it at setup and the clear at cleanup before _RETASK_PERSISTENT_CHARACTER"
}
```

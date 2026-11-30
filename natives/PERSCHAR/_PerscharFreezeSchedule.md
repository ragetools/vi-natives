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
 "estimate_evidence": "perschar index via resolver 140445600; rec+0x28: if +0x48->+0x18 set, +0x41=1 and +0x44=+0x10 (snapshot); 0x2C60 clears +0x41; scripts call it on _TAG_GET_PERSCHAR_INDEX when taking a perschar over"
}
```

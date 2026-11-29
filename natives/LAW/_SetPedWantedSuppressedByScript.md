---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_PED_WANTED_SUPPRESSED_BY_SCRIPT

```c
// 0xB6D3463D3684A7C8
void _SET_PED_WANTED_SUPPRESSED_BY_SCRIPT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E918E0",
 "calls": 1130,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_PED_WANTED_SUPPRESSED_BY_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): true adds the calling script thread id to the ped component list +0x5f44 (cap +0x5f3c) and fires an event on the first add, false removes it; bracket unordered, no sibling named; unchanged"
}
```

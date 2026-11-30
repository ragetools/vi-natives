---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TOGGLE_ROBBERY_EVENTS_FOR_SCRIPT

```c
// 0x3B9D8736CB06CE45
void _TOGGLE_ROBBERY_EVENTS_FOR_SCRIPT(BOOL p0, Ped p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A580",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_TOGGLE_ROBBERY_EVENTS_FOR_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "current script thread id added (true) to a ped component set (141680e70) or, ped null, global set DAT_14ab76ce0 in the robbery block, removed on false; scripts call (0, null) on cleanup"
}
```

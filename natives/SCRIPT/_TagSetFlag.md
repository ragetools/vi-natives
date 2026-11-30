---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_SET_FLAG

```c
// 0x86F40BC640AB7F07
void _TAG_SET_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468420",
 "calls": 378,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_SET_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(tag,bool): 141e0b530(registry, tag, current script, 6, bool) resolves the (tag, script) record and sets or clears record flag 6; scripts set it after configuring a ped or prop. Flag meaning unknown."
}
```

---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DISCOVERABLE_ATTRIBUTE

```c
// 0x52A875784069DC29
int _GET_DISCOVERABLE_ATTRIBUTE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD17D0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DISCOVERABLE_ATTRIBUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, key hash) -> hash: FUN_143ce2b70 finds the record in location table DAT_149e25078 (SwissTable groups, FUN_142f6a010) and probes its +0x20 (key, value) table; keys 0xE6E17F14 \"name\", 0xF9BFC9A0, 0x538B0350; the bracket GET_DIFFERENCE..GET_DOOR forces a D[I-O] noun, DISCOVERABLE rests only on the \"Discovered\" key of 0x583F"
}
```

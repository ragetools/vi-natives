---
ns: MISC
aliases: ["ADVANCE_CLOCK_DATE"]
confidence: rage.tools estimate low
---
## _ADD_VALUE_TO_CONTENT_ITEM

```c
// 0x61BC3587F75FBDFC
void _ADD_VALUE_TO_CONTENT_ITEM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCD790",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_ADD_VALUE_TO_CONTENT_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "143ceb040 looks the hash up in content map 0x1492dff90 (0x510-byte entries) and applies the second int to the entry; gamemodes calls it from an event handler with (f_8, f_C). No official name in the window fits."
}
```

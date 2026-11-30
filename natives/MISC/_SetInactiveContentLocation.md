---
ns: MISC
aliases: ["_SET_LOCATION_TERTIARY_FLAG"]
confidence: rage.tools estimate low
---
## _SET_INACTIVE_CONTENT_LOCATION

```c
// 0x87417DE2610632F0
void _SET_INACTIVE_CONTENT_LOCATION(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7690",
 "calls": 124,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_INACTIVE_CONTENT_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "as 0x4B59 but sets flag 3 of the content-location entry (0x142f69140); billionaireconfront toggles a dozen ammunation_* location hashes together, hangout script resets three. Flag meaning guessed."
}
```

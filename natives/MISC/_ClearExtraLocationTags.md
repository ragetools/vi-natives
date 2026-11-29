---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_EXTRA_LOCATION_TAGS

```c
// 0x9BFDBBCCD9146AD2
void _CLEAR_EXTRA_LOCATION_TAGS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE1C0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_EXTRA_LOCATION_TAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash): thunk 142f69650 finds the content-location entry (141522d20 on DAT_149e25070), zeroes the tag count +0x2c (the list _ADD_CONTENT_LOCATION_TAG appends to) and refreshes it (140314900 on DAT_149e24fe0); must sort between _CLEAR_DOOR_FLAGS_REQUEST and CLEAR_FAR_DRAW_VEHICLES, so the noun cannot start CONTENT; EXTRA is a placeholder"
}
```

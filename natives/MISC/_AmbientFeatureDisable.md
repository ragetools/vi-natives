---
ns: MISC
confidence: rage.tools estimate low
---
## _AMBIENT_FEATURE_DISABLE

```c
// 0xA87140F904F2F433
void _AMBIENT_FEATURE_DISABLE(BOOL p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BCB30",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_AMBIENT_FEATURE_DISABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, id, int); 14263bcd0 posts message 0xBFA75777 or 0xE96B33EB (by the bool) with active byte 0 through 141c9ca20; shared clears f_14 after it; pair of 0x652BC3636B839F7A (byte 1); nouns guessed to sort after _ADD_PROP_TO_MINIMAP and before BUSYSPINNER_OFF"
}
```

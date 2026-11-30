---
ns: MISC
confidence: rage.tools estimate low
---
## _ADD_CONTENT_ITEM_FLAG

```c
// 0xC9C018F36DC45F85
void _ADD_CONTENT_ITEM_FLAG(int p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CCD5B0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "MISC::_ADD_CONTENT_ITEM_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "143ceb090 converts the 2-cell System.Guid (145335670), finds the hash in map 0x1492dff90 (0x510-byte entries) and 142b32e30 adds the flag hash; scripts loop a list of hashes onto one item and Guid."
}
```

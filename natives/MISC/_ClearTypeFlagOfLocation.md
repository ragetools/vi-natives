---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_TYPE_FLAG_OF_LOCATION

```c
// 0xB2BE85D00ECEEAB4
void _CLEAR_TYPE_FLAG_OF_LOCATION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCE5D0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_TYPE_FLAG_OF_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, flag index): thunk 142f6bed0 finds the record in map DAT_149e25080 (next to the location table) and 145ed0970 clears bit n of the bitset +0x68; 0x627A (142f6bea0, SET_ range) is the setter with the same (0xD7AA9C01, 14) calls; follows 0xC663 (clear location flag); noun is a placeholder chosen to sort after 0x14F1"
}
```

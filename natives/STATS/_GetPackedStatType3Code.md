---
ns: STATS
confidence: rage.tools estimate low
---
## _GET_PACKED_STAT_TYPE_3_CODE

```c
// 0x2942C9D941FA1070
int _GET_PACKED_STAT_TYPE_3_CODE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD29D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "STATS::_GET_PACKED_STAT_TYPE_3_CODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, character hash) -> hash or -1: 142f74850 finds the group in the third sorted index DAT_1492dfb80 +0x68 and returns the member whose record +0x2c equals the character (scripts pass _GET_PLAYER_CHARACTER_HASH); 0xB33E dispatches 1/2/3 to 0x1AAA/0x89E6/this one, so it is their third sibling; the word TYPE_3 is a placeholder and the siblings' PACKED_STAT names look doubtful (the"
}
```

---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_TAG_BIT_OF_LOCATION_GROUP

```c
// 0x627AE424B521075B
void _SET_TAG_BIT_OF_LOCATION_GROUP(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8A50",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_TAG_BIT_OF_LOCATION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int bit): thunk 0x142f6bea0 finds the 0x78-byte record in table 0x149e25080/88 (beside location table 0x149e25070) with 0x14060bf10 and 0x142f6be80 sets bit 'bit' of the bitset at +0x68; scripts pass (0xD7AA9C01, 14) in an if/else with 0xB2BE85D00ECEEAB4 (its clear twin, CLEAR_ range); noun is a placeholder"
}
```

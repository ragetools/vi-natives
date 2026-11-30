---
ns: MISC
aliases: ["_SET_TAG_BIT_OF_LOCATION_GROUP"]
confidence: rage.tools estimate low
---
## _SET_POI_GROUP_TAG_BIT

```c
// 0x627AE424B521075B
void _SET_POI_GROUP_TAG_BIT(int p0, int p1);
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
 "estimate": "MISC::_SET_POI_GROUP_TAG_BIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, bit): 0x14060bf10 finds the 0x78-byte record in map 0x149e25080 (beside the location table) and 0x143cdc780 sets bit n of the bitset at +0x68; gamemodes alternates it with B2BE (clear twin) on (0xD7AA9C01, 14)."
}
```

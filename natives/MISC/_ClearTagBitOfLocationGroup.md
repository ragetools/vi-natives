---
ns: MISC
aliases: ["_CLEAR_TYPE_FLAG_OF_LOCATION"]
confidence: rage.tools estimate low
---
## _CLEAR_TAG_BIT_OF_LOCATION_GROUP

```c
// 0xB2BE85D00ECEEAB4
void _CLEAR_TAG_BIT_OF_LOCATION_GROUP(int p0, int p1);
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
 "estimate": "MISC::_CLEAR_TAG_BIT_OF_LOCATION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "143cea6d0 finds the 0x78-byte record in table 0x149e25080 (14060bf10) and clears bit n of its bitset at +0x68; gamemodes calls it in an if/else with 0x627AE424B521075B, its set twin, passing (0xD7AA9C01, 14)."
}
```

---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _RELEASE_ITEM_SETUP

```c
// 0x18E5C2204FFA7A1F
void _RELEASE_ITEM_SETUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8CC00",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_RELEASE_ITEM_SETUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 1424ef5c0(hash, 1): finds the record with +0x10 == hash in list 14a4b9c2c/30 (the setup definitions 0x07F7 reads), checks the owner (14586bc60), removes and frees it; robbergetawaydriver releases two such hashes on cleanup"
}
```

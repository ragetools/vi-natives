---
ns: PED
confidence: rage.tools estimate low
---
## _GET_BUDDIES_OF_PED

```c
// 0xABF64623D443A26C
int _GET_BUDDIES_OF_PED(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCA760",
 "calls": 78,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_BUDDIES_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &int array) -> count: FUN_142145b10 walks the ped's group (component FUN_145226dc0 +0x680 group id) members that are peds other than itself and appends handles; scripts loop it on PLAYER_PED_ID looking for the other player ped; the bracket after GET_CARRIER_AS_MOUNT cannot hold such a name, so that anchor is doubted"
}
```

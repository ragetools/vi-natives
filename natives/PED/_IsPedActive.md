---
ns: PED
aliases: ["VI_IS_PED_USABLE"]
confidence: rage.tools exe-behaviour-medium
---
## _IS_PED_ACTIVE

```c
// 0x2E7315027B8AAD03
BOOL _IS_PED_ACTIVE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCFBB0",
 "calls": 15769,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_140437210(ped,flags): ped exists and is not dead/dying/ragdoll/knocked out (FUN_140437460/550/510/440, FUN_144f988f0), flag bits 1,2,4,1024 exempting states; 15769 calls, flags 1026 almost always; stem must be IS_PED_A[B-H] between IS_PED_A_PLAYER and IS_PED_AIMING_FROM_COVER",
 "scripthook_vi_guess": "VI_IS_PED_USABLE",
 "scripthook_vi_confidence": "verified-descriptive"
}
```

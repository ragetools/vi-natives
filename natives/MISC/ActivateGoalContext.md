---
ns: MISC
confidence: rage.tools exe-behaviour+list-signature-differs
---
## ACTIVATE_GOAL_CONTEXT

```c
// 0xA2BD4F18E965537B
int ACTIVATE_GOAL_CONTEXT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C04220",
 "calls": 3969,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "RDR2 name; hash -> int, adds the hash to the current script thread's set (TLS thread +0x348, maps DAT_147bc5d00/d20) with special cases (0x4458b172 tweaks the player ped, 0x7eac8271 clears a global); exact pair of EB6E (2885 vs 2884 calls with the same hashes 0x6BF475D4...), its RDR2 call-context fingerprint (REQUEST_*_VISIBILITY_TRACKING, CREATE_TRACKED_POINT, IS_CAM_DATA_DICT_LOADED) matches; si"
}
```

---
ns: MOBILE
confidence: rage.tools estimate low
---
## _CAN_PED_USE_PHONE_CAMERA

```c
// 0xCA39FC3F1EE623A8
BOOL _CAN_PED_USE_PHONE_CAMERA(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C126C0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MOBILE::_CAN_PED_USE_PHONE_CAMERA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 1424bc7b0: C8FC's check 1424bc770, move-blend state (144d9f7c0 +0x14, 144f14c70), 144e63d10/141520f60, and not flag 0x6FB74C59 (140117e30); phone helper family 1424bc700..820 shared with C8FC/6B35/9969; gamemodes enables option 4 when on foot, not parachuting and this is true; camera word is a guess"
}
```

---
ns: MOBILE
confidence: rage.tools exe-ghidra-consensus-3
---
## _CAN_PED_USE_PHONE_CAMERA

```c
// 0xCA39FC3F1EE623A8
BOOL _CAN_PED_USE_PHONE_CAMERA(Ped p0);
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
 "evidence": "ped -> 1424bc7b0: 0xC8FC's check 1424bc770, motion state (144d9f7c0 +0x14, 144f14c70), 141520f60, and not flag 0x6FB74C59; story000 requires it, not in vehicle and no parachute before _GET_CURRENT_NUMBER_OF_LOCAL_PHOTOS. | third blind reading agrees: _CAN_PED_USE_MOBILE_PHONE_CAMERA"
}
```

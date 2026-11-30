---
ns: MOBILE
confidence: rage.tools exe-ghidra-medium
---
## _CAN_PED_USE_MOBILE_PHONE

```c
// 0xC8FCA87ACD4A3FA2
BOOL _CAN_PED_USE_MOBILE_PHONE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C12660",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> 1424bc770(+0x9c): false when component 144e58980 exists or the task tree (+0x650) runs task 0x72, else true; scripts gate the 'camera' phone app on it together with !IS_PED_IN_ANY_VEHICLE.",
 "estimate": "MOBILE::_CAN_PED_USE_MOBILE_PHONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 1424bc770(+0x9c): false when component 144e58980 exists or the task tree (+0x650) holds task type 0x72, else true; callers gate scheduled calls on it with !IS_PED_IN_ANY_VEHICLE; the phone link rests on the neighbours only"
}
```

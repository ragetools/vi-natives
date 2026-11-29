---
ns: PED
confidence: rage.tools estimate low
---
## _BLOCK_PED_GETUP_FOR_TIME

```c
// 0xC3085EDD7CED87A3
void _BLOCK_PED_GETUP_FOR_TIME(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC6F20",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_BLOCK_PED_GETUP_FOR_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, ms) -> FUN_14461d9b0: component FUN_141223540 (created) dword +0x198 = max(itself, now + ms); durations 0..10000 beside SET_PED_CONFIG_FLAG 487 and 0x54B629567F80CD9A; after 0x6B50, before _CAN_PED_HEAR_TARGET_PED; what the timer blocks is not read"
}
```

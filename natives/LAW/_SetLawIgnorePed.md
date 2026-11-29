---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_LAW_IGNORE_PED

```c
// 0x3C5C1656AED113D2
void _SET_LAW_IGNORE_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90A40",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_LAW_IGNORE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_143e960e0 sets bit 26 of ped law component +0x10; scripts clear it on tagged peds next to 0x8A9E; meaning unread; between _SET_ITEM_PROMPT_INFO_REQUEST and _SET_LOOT_CASH_AMOUNT"
}
```

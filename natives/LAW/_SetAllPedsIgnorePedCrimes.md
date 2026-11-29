---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_ALL_PEDS_IGNORE_PED_CRIMES

```c
// 0xC1633965659D7DBA
void _SET_ALL_PEDS_IGNORE_PED_CRIMES(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8FEF0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_ALL_PEDS_IGNORE_PED_CRIMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> void: 143e96ee0 sets bit 27 of the ped law component flags (1420a0320 +0x10), the word wave 3 read bits 5/18/20/26 of; scripts set it on the player beside 0xCC94 (bit 20) and SET_PED_CONFIG_FLAG(948, 0); what bit 27 does is unread; after SET_ALL_NEUTRAL_RANDOM_PEDS_FLEE_THIS_FRAME"
}
```

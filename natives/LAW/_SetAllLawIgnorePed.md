---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_ALL_LAW_IGNORE_PED

```c
// 0x3DB4761858FD0535
void _SET_ALL_LAW_IGNORE_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8FE00",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_ALL_LAW_IGNORE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_143e96f30 sets bit 18 of the ped law component flags (FUN_1420a0320 +0x10); what bit 18 does is unread; scripts set it on the player beside SET_PED_CONFIG_FLAG and CLEAR_PLAYER_WANTED_LEVEL; one of six +0x10 bit setters in this run (bits 5, 18, 20, 22, 24, 26); after 0xD6F4, before SET_ALL_NEUTRAL_RANDOM_PEDS_FLEE_THIS_FRAME"
}
```

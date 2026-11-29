---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_CAN_LAW_ARREST_PED

```c
// 0x3F4D07D3293F5738
void _SET_CAN_LAW_ARREST_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E901C0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SET_CAN_LAW_ARREST_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_143e968e0 stores !bool in bit 5 of ped law component +0x10 (a cannot-flag); scripts clear it beside SET_EVERYONE_IGNORE_PLAYER / SET_POLICE_IGNORE_PLAYER; ARREST is the model's word, not shown; between SET_ANIM_FILTER and SET_CLOUD_SETTINGS_OVERRIDE"
}
```

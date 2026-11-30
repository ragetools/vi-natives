---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_CAN_LAW_ARREST_PED

```c
// 0x3F4D07D3293F5738
void _SET_CAN_LAW_ARREST_PED(Ped p0, BOOL p1);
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
 "estimate_evidence": "stores !toggle in bit 5 of the ped's law component flags (a cannot-flag); scripts set 1 on the player at cleanup and 0 on peds entering panic locomotion"
}
```

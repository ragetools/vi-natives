---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_ALERTED_STATE

```c
// 0x560614D4B5362510
void _SET_PED_ALERTED_STATE(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB7D0",
 "calls": 93,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_ALERTED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141a47840 sets or clears bit 14 of +0x6c in ped component 0x40 (FUN_144ef6280). Toggled on PLAYER_PED_ID around script area events and set on law peds given stun loadouts; the bit's meaning is a guess."
}
```

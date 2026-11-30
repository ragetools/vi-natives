---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_POSITIONED_LIGHT_DEFINITION

```c
// 0x0321DB0FF7E8A7FE
void _SET_POSITIONED_LIGHT_DEFINITION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045086D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_POSITIONED_LIGHT_DEFINITION",
 "estimate_confidence": "low",
 "estimate_evidence": "light manager record (DAT_14a02d000+0x28)[index*0x90] +0x44 = definition, then copies that definition (flags, colour, floats) from the manager's list into the record; gamemodes sets it for the selected record"
}
```

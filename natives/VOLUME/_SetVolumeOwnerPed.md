---
ns: VOLUME
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VOLUME_OWNER_PED

```c
// 0xAA1583712AD20CFC
void _SET_VOLUME_OWNER_PED(int volume, Ped p1, BOOL toggle);
```

## Parameters
* **volume**:
* **p1**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A95180",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Resolves the volume (as GET_VOLUME_SCALE) and a ped, gets or adds an owner record for the volume and adds/removes the ped in its 8-slot list; coastguardstealhelis calls it after SET_PED_DEFENSIVE_AREA_VOLUME with that volume. | blind second reading: _SET_VOLUME_OWNER_PED"
}
```

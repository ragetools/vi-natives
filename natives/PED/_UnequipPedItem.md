---
ns: PED
confidence: rage.tools estimate low
---
## _UNEQUIP_PED_ITEM

```c
// 0xA695E3A53E47CFC5
void _UNEQUIP_PED_ITEM(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDC9D0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_UNEQUIP_PED_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash): FUN_144bdda40 resolves the ped and calls FUN_140e6d5a0(ped, hash); called on the player and partner with 0x19FD2456 and on perschar peds; operation unknown; bracket _TRY_TO_CLAIM_PERSCHAR_OWNERSHIP < x < _UNRESERVE_AMBIENT_PEDS"
}
```

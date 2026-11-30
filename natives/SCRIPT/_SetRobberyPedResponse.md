---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_ROBBERY_PED_RESPONSE

```c
// 0xD5E67457C2683A11
void _SET_ROBBERY_PED_RESPONSE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A3B0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_ROBBERY_PED_RESPONSE",
 "estimate_confidence": "low",
 "estimate_evidence": "ped component 0x4a (140d01e10) stores the byte at +0x5ec0; helper 142dc3ad0 also reached by _SET_ROBBERY_SITE_STATE; one call: player ped with 4 in intro setup; noun guessed"
}
```

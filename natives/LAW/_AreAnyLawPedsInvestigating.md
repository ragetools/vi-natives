---
ns: LAW
confidence: rage.tools listing-guess
---
## _ARE_ANY_LAW_PEDS_INVESTIGATING

```c
// 0xD8FBD72A131C3CB4
void _ARE_ANY_LAW_PEDS_INVESTIGATING(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E92770",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SUPPRESS_LAW_INVESTIGATION_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "void setter: resolves the ped's law/crime record (SharedBy58) and sets bit 23 of its +0x10 flags from the bool, so the guide's ARE_ANY_* (a query) is wrong; scripts toggle it with 0x7B8D/0x6966/0xB59B on the player; LAW run after SUPPRESS_CRIME_THIS_FRAME, exact noun a guess"
}
```

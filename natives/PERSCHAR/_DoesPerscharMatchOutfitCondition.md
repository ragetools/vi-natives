---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _DOES_PERSCHAR_MATCH_OUTFIT_CONDITION

```c
// 0x99AD1AF85893C271
BOOL _DOES_PERSCHAR_MATCH_OUTFIT_CONDITION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E83E10",
 "calls": 58,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_DOES_PERSCHAR_MATCH_OUTFIT_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "perschar hash -> its ped, then the same outfit condition table 0x14ab569e0 check (0x1427a3dc0); scripts pass _GET_PLAYER_CHARACTER_HASH / _GET_PARTNER_PLAYER_CHARACTER_HASH with 0x434FA23F, 0x9D84E0AF, 0x57CFC611"
}
```

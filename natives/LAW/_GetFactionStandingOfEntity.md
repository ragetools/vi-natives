---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_FACTION_STANDING_OF_ENTITY

```c
// 0x1DF6322485C715F2
Hash _GET_FACTION_STANDING_OF_ENTITY(Entity p0, int p1, Entity p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C0ACB0",
 "calls": 10,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "LAW::_GET_FACTION_STANDING_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "14155a430: faction component (as _GET_ENTITY_FACTION) under lock 0x1492c73e8, looks up the ped's entry and 142aef980 returns a hash. Scripts pass PLAYER_PED_ID twice and compare to \"none\" or switch on it."
}
```

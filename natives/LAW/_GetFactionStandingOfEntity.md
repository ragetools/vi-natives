---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_FACTION_STANDING_OF_ENTITY

```c
// 0x1DF6322485C715F2
unsigned int _GET_FACTION_STANDING_OF_ENTITY(Entity p0, int p1, Entity p2, BOOL p3);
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
 "estimate_evidence": "confidence:low: (entity, faction hash, ped, bool) -> int via 14155a430/14155a4e0: faction component 144fc04a0 (as _GET_ENTITY_FACTION), lock 1492c73e8 (as 8E36), 142aef980. Called with \"law\" (result >= 5 tested) and 0x15EC0179"
}
```

---
ns: LAW
aliases: ["_IS_ENTITY_IN_FACTION_ZONE"]
confidence: rage.tools estimate low
---
## _IS_ENTITY_IN_CRIME_AREA_OF_FACTION

```c
// 0x5AF525F1D06C8F78
BOOL _IS_ENTITY_IN_CRIME_AREA_OF_FACTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1B100",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_IS_ENTITY_IN_CRIME_AREA_OF_FACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "142081f50: same zone component as 0xDF23, tests the entity against a faction hash via 140c28fd0 (mask 0x1ffff); shares 140c5f790 with _DOES_FACTION_EXIST/_IS_FACTION_OF_TYPE; calls pass the \"law\" hash."
}
```

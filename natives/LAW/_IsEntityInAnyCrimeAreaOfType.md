---
ns: LAW
aliases: ["_IS_ENTITY_IN_ANY_ZONE_OF_TYPE"]
confidence: rage.tools estimate low
---
## _IS_ENTITY_IN_ANY_CRIME_AREA_OF_TYPE

```c
// 0xDF2317713B018019
BOOL _IS_ENTITY_IN_ANY_CRIME_AREA_OF_TYPE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1B0A0",
 "calls": 21,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_IS_ENTITY_IN_ANY_CRIME_AREA_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "145daa110: entity law/zone component (+0x9c, lock 1492c73e8) and its position (+0x70) go to 140b1ff50, which tests the entity's zones for the given type; scripts test (PLAYER_PED_ID,0) in law/wanted checks."
}
```

---
ns: LAW
confidence: rage.tools estimate low
---
## _IS_ENTITY_IN_ANY_ZONE_OF_TYPE

```c
// 0xDF2317713B018019
BOOL _IS_ENTITY_IN_ANY_ZONE_OF_TYPE(Entity p0, int p1);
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
 "estimate": "LAW::_IS_ENTITY_IN_ANY_ZONE_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145daa110: entity 140d36970 -> 140f0d410(type, entity): zone membership component 144fc04a0 (+0x9c) under lock 0x1492c73e8, 140b1ff50 tests the entity's zones for type n; same test as 0xB175 for coords; scripts pass PLAYER_PED_ID with 0 and 4"
}
```

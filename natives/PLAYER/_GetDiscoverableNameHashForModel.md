---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_DISCOVERABLE_NAME_HASH_FOR_MODEL

```c
// 0xDA2DD28D9463378A
int _GET_DISCOVERABLE_NAME_HASH_FOR_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C09650",
 "calls": 28,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(model) -> 1416d1e40: archetype 1400bf810, 1428459f0 writes the name hash when its kind >= 7. The result feeds _SET/_GET_HAS_PLAYER_DISCOVERED_CHARACTER_NAME_SP; sorts after GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY (\"AND\" < \"FOR\")"
}
```

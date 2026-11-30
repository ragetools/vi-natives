---
ns: LAW
aliases: ["_GET_PED_CRIMES_AGAINST_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_PED_CRIMES_BY_WITNESS

```c
// 0x6FA1A1E83DD2C8BE
int _GET_PED_CRIMES_BY_WITNESS(Entity p0, int p1, Entity p2, Any* p3);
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
 "rva": "0x03C1AE40",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "LAW::_GET_PED_CRIMES_BY_WITNESS",
 "estimate_confidence": "low",
 "estimate_evidence": "141dccde0: same shape as 0x5637/0x1B17, walks the entity law record map, fills a script array of record ids and returns the count; shared.cs calls (PLAYER_PED_ID,0,PLAYER_PED_ID,&ids) after 0x15FA and loops the ids."
}
```

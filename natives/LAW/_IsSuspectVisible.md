---
ns: LAW
confidence: rage.tools estimate low
---
## _IS_SUSPECT_VISIBLE

```c
// 0xD9B76CBFB7A7D4EB
BOOL _IS_SUSPECT_VISIBLE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD2310",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_IS_SUSPECT_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns byte +0x244 of the ped's law/crime component (ECS slot 0x10, shared with _GET_PED_CRIMES_ENTRY/_GET_ENTITY_FACTION). Scripts bail out of an offer when it is true for the player or partner. Noun is a guess."
}
```

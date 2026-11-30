---
ns: LAW
aliases: ["_REGISTER_TERRITORY_IN_GROUP"]
confidence: rage.tools estimate low
---
## _REGISTER_SCRIPT_COMPOUND_FACTION

```c
// 0x8637ED34701B9A10
void _REGISTER_SCRIPT_COMPOUND_FACTION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C10710",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_REGISTER_SCRIPT_COMPOUND_FACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Gets or creates a group record keyed by arg 1 (142afa610) and appends arg 2 to its 4-byte array unless present; the one call passes a faction hash (\"criminal\" when _IS_FACTION_OF_TYPE) and a second hash."
}
```

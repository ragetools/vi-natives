---
ns: MISC
aliases: ["_SET_FLOW_GROUP_STARTED"]
confidence: rage.tools estimate low
---
## _SET_FACTION_DISCOVERED

```c
// 0xC6C58556C9D87144
void _SET_FACTION_DISCOVERED(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C15350",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_FACTION_DISCOVERED",
 "estimate_confidence": "low",
 "estimate_evidence": "Group record byte +0 set to 1 once, then posts event 0 to DAT_14ab7f658; called with literal group hashes beside _ADD_TERRITORY_ACTIVITY."
}
```

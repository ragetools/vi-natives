---
ns: PROPSET
aliases: ["PLAYER_CLEAR_LAST_VEHICLE"]
confidence: rage.tools estimate low
---
## _MODIFY_OBJECTS_IN_PROP_SET

```c
// 0x91076E7ED67819C1
void _MODIFY_OBJECTS_IN_PROP_SET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04503FC0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PROPSET::_MODIFY_OBJECTS_IN_PROP_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the prop set by id (same lookup as _DELETE_PROP_SET), then for each entity of the set calls a vfunc on its +0xa8 component with code 0x2e and the entity handle; called from a prop-set wrapper method beside _HAS_PROP_SET_LOADED_2."
}
```

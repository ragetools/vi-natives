---
ns: MISC
aliases: ["_GET_DISCOVERABLE_COORDS"]
confidence: rage.tools estimate low
---
## _GET_DISCOVERABLE_LOCATION_ANCHOR_COORDS

```c
// 0x46672075B8E14E2E
Vector3 _GET_DISCOVERABLE_LOCATION_ANCHOR_COORDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1840",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_DISCOVERABLE_LOCATION_ANCHOR_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce1e70(out, location, 0) returns the location record's position; scripts measure distance from the player to it, pass it to GET_INTERIOR_AT_COORDS and _REGISTER_INTERACTION_GROUP. Same location table as 0x52A8."
}
```

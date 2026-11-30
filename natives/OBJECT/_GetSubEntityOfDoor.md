---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_SUB_ENTITY_OF_DOOR

```c
// 0xCE5A199ACE0F5739
Entity _GET_SUB_ENTITY_OF_DOOR(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3440",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "OBJECT::_GET_SUB_ENTITY_OF_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "Door id -> FUN_140686700 door record -> entity of +0x2C -> a linked child entity (child list or handle +0x3d0), returned as a 2-cell entity; scripts pass _GET_DOOR_FROM_HASH and check DOES_ENTITY_EXIST."
}
```

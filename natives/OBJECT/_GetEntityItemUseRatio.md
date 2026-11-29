---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_ITEM_USE_RATIO

```c
// 0x454346F206AFD13A
float _GET_ENTITY_ITEM_USE_RATIO(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13480",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "entity -> 144c1fef0: item component 144fa4e80 min(+0x258 / +0x270, 1.0) as a float (0 when +0x270 is 0); callers delete the carriable when both hands' items read 1.0, and add a step fraction to it before 0xDB50 (_SET_LIQUID_LEVEL_FOR_ENTITY estimate); sorts after 0x25CD"
}
```

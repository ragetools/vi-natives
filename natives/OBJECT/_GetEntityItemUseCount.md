---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_ITEM_USE_COUNT

```c
// 0x6EEF8131DFB05192
unsigned int _GET_ENTITY_ITEM_USE_COUNT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C133C0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "entity (140350170) -> 144c1ffd0: world-item component 144fa4e80 +0x258 int (the field wave-4 _GET_ITEM_INTERACTION_ITEM_COUNT reads); 0x25CD reads its total +0x270 and 0x4543 returns +0x258/+0x270; between GET_CLOUD_TIME_AS_INT and _GET_MOBILE_PHONE_STATE_FOR_PED; the word 'use' is a guess"
}
```

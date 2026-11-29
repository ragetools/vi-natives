---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_ITEM_USE_LIMIT

```c
// 0x25CD72995F2B7D30
unsigned int _GET_ENTITY_ITEM_USE_LIMIT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13420",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "entity -> 144c1ff80: item component 144fa4e80 +0x270 int, the divisor in 0x4543; the caller takes max(it, 4) as the step count of a consume loop with 0x4543 and 0xDB50; sorts between 0x6EEF and 0x4543"
}
```

---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_MAP_STATE_TARGET

```c
// 0x13280013DA93A704
unsigned int _GET_MAP_STATE_TARGET(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C19760",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(key hash) -> 145820400 -> 141a93790: record 1409381e0 (the table _GET_ACTIVE_MAP_STATE reads at +0x130), field +0x134, the target value; activityhub compares it with value hashes in a change callback; GET_ELEVATOR_STATE < x < GET_OPEN_RATIO_OF_ELEVATOR_DOORS"
}
```

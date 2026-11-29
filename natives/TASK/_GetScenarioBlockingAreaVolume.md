---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCENARIO_BLOCKING_AREA_VOLUME

```c
// 0x4BB3B03E90B90753
int _GET_SCENARIO_BLOCKING_AREA_VOLUME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445ED20",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(blocking area id) -> volume: 1413b7690 resolves the id (1408bc570, class 0xF9C09F8B) and returns the volume handle of +0x20 (140a613d0), -1 if none; scripts call it after _IS_SCENARIO_BLOCKING_AREA_VALID and test DOES_VOLUME_EXIST before REMOVE_SCENARIO_BLOCKING_AREA"
}
```

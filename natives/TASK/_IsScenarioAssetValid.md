---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _IS_SCENARIO_ASSET_VALID

```c
// 0x96D7EF6B315A0371
BOOL _IS_SCENARIO_ASSET_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04460110",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(scenario type hash) -> bool: 14548f2d0(store, module 0x2f, hash) finds the entry; scripts call it on two type hashes before _HAS_SCENARIO_TYPE_LOADED; 'asset' word guessed, sorts before _IS_SCENARIO_BLOCKING_AREA_VALID"
}
```

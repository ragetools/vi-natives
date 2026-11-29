---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_RESET_SCOPE_PED_STATES_WITH_EXCEPTIONS

```c
// 0xD9E372B0B61F3C45
void _TAG_RESET_SCOPE_PED_STATES_WITH_EXCEPTIONS(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468370",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(scope, hash array) -> 14446ff60 walks the current script's scope (142a1dcb0) like 0xB207, but its lambda 1444702b0 skips tags in the array and, for ped/perschar items, sets decorators 0x4C481189, 0xB0D1ECA3, 0x4AE1A221 to 0; scripts call it in the branch where the other calls 0xB207(scope); X_SUFFIX before X"
}
```

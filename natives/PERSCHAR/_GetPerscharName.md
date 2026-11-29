---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _GET_PERSCHAR_NAME

```c
// 0x45651669594B90BA
int _GET_PERSCHAR_NAME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDF80",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "perschar info hash -> record (FUN_144fcd1c0) +0x3c hash; scripts box it as HashString into a localized format (0x2383CE86E9D52467) next to discovered-name checks: the display name; sorts between _GET_PERSCHAR_MODEL_NAME and _GET_PERSCHAR_OUTFIT"
}
```

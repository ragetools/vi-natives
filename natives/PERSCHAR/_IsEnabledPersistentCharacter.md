---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _IS_ENABLED_PERSISTENT_CHARACTER

```c
// 0x948B09AA2AC2853C
BOOL _IS_ENABLED_PERSISTENT_CHARACTER(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF740",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "perschar info hash -> !(record +0x188) && record +0x194 == 0; +0x188 is the byte _ENABLE_/_DISABLE_PERSISTENT_CHARACTER write (FUN_141110fc0), which also checks +0x194; word order forced by the bracket (IS_C..IS_F)"
}
```

---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_AREA_NAME_HASH

```c
// 0x17FA81CF6B917402
int _GET_SCRIPT_AREA_NAME_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C19990",
 "calls": 740,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "area id (144f1f810) -> +0x10, the value _CREATE_SCRIPT_AREA stores from its first argument (the reverse of 07DF), 0 if absent; scripts switch on it or compare it with a stored hash in area event handlers"
}
```

---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _LOG2

```c
// 0x955C8F255C4B8419
float _LOG2(float p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8E580",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Returns log2f of its float argument; follows LOG10 (log10f) in the handler table and sorts after it"
}
```

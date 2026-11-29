---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_SCOPE_INDEX

```c
// 0xF79AD226796B2023
int _TAG_GET_SCOPE_INDEX(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044678C0",
 "calls": 68,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(scope) -> int via 144472830 -> 142a19220(mgr, scope); scripts only compare two results, X(current scope) < X(0xBBA0EB78) and >= X(0xAF610D4B): an ordinal of scopes in the mission; between SCENARIO_POINT and TRANSFORM"
}
```

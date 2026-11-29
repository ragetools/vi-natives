---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_LOCALIZED_TEXT_WITH_ARGS

```c
// 0xC353F42F8DF7CA46
Any _CREATE_LOCALIZED_TEXT_WITH_ARGS(int p0, int p1, Any p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03758940",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "143758b00 is the body _CREATE_LOCALIZED_TEXT (0x2383) tail-calls with no args; this takes the same 3 cells plus an object[] that 143758bb0 converts into format arguments; sorts between _CREATE_EMPTY_LOCALIZED_TEXT and _CREATE_LOCALIZED_TEXT (underscore below end)"
}
```

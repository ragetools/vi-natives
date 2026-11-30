---
ns: MISC
aliases: ["_GET_STATUS_OF_SAVE_REQUEST"]
confidence: rage.tools estimate low
---
## _GET_STATUS_OF_REQUEST_IN_SLOT

```c
// 0x51BF6DDF6E7237B1
int _GET_STATUS_OF_REQUEST_IN_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87CA0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_STATUS_OF_REQUEST_IN_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns a status dword for slot 0 or 1 (globals 0x1478b2738/0x1478b2750), 2 for other slots; scripts that start a request with 0x067CE418333A1B8A(slot, ..) wait while status(0) or status(1) == 1 (in progress)."
}
```

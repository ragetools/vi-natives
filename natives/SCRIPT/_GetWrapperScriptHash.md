---
ns: SCRIPT
aliases: ["_GET_WRAPPER_SCRIPT_ID"]
confidence: rage.tools estimate low
---
## _GET_WRAPPER_SCRIPT_HASH

```c
// 0xB26F723EC6E0F618
int _GET_WRAPPER_SCRIPT_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88BD0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_WRAPPER_SCRIPT_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the given thread to a related script thread (callee shared with HAS_ADDITIONAL_TEXT_LOADED), returns its dword +0x420 or a default string hash; scripts call it with GET_ID_OF_THIS_THREAD next to HAS_ADDITIONAL_TEXT_LOADED and cache both."
}
```

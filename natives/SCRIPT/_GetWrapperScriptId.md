---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_WRAPPER_SCRIPT_ID

```c
// 0xB26F723EC6E0F618
int _GET_WRAPPER_SCRIPT_ID(int p0);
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
 "estimate": "SCRIPT::_GET_WRAPPER_SCRIPT_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (threadId) -> int: 141907600 resolves the given thread to a related thread (1454bfed0, state +0x344 not 4..7, flag +0x398), 144f61f30 then returns that thread's dword +0x420; always called with GET_ID_OF_THIS_THREAD; sorts between GET_WIND_SPEED and HAS_ADDITIONAL_TEXT_LOADED, so the noun is forced; meaning of +0x420 unknown"
}
```

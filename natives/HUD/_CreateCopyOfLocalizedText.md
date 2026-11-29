---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_COPY_OF_LOCALIZED_TEXT

```c
// 0xEA1B663679B66ED1
Any _CREATE_COPY_OF_LOCALIZED_TEXT(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03758750",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(LocalizedText) -> LocalizedText: 143759820 builds a new text object (145eef1c0) from the given one; every call site replaces a field with the copy and disposes the old one (System_IDisposable.Method_0); sorted text block, before _CREATE_EMPTY_LOCALIZED_TEXT"
}
```

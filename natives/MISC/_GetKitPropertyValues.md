---
ns: MISC
aliases: ["_GET_KIT_TAG_VALUES"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_KIT_PROPERTY_VALUES

```c
// 0xE5F387B05E55867B
BOOL _GET_KIT_PROPERTY_VALUES(int kit, Hash property, Any* values);
```

## Parameters
* **kit**:
* **property**:
* **values**:

## Return value

## Research
```json
{
 "rva": "0x03E86390",
 "calls": 86,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Fills a script array with hash values of a kit property keyed by hash; scripts ask Hash(\"Style\") and Hash(\"kitType\") and read element 0. | third blind reading agrees: _GET_KIT_PROPERTY"
}
```

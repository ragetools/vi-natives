---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_SCRIPT_AREA_DISPLAY_HASH

```c
// 0x8D0C84EEE94B8C82
int _GET_SCRIPT_AREA_DISPLAY_HASH(int area);
```

## Parameters
* **area**:

## Return value

## Research
```json
{
 "rva": "0x03C19820",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Script area: first non-zero int of extensions 0x1e, 0x92, 0x95, 0x67; scripts write it into a databinding field for the current area. | third blind reading agrees: _GET_SCRIPT_AREA_CONTENT_HASH"
}
```

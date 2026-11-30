---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_KIT_TYPE

```c
// 0x8AF34C79C135154E
int _GET_KIT_TYPE(int kit);
```

## Parameters
* **kit**:

## Return value

## Research
```json
{
 "rva": "0x03E863F0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "kit -> 143e4b130: kit lookup then 143e4b1a0 list, returns its first value; callers switch on it as an enum. | blind second reading: _GET_KIT_TYPE"
}
```

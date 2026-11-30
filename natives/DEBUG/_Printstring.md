---
ns: DEBUG
aliases: ["PRINTSTRING"]
confidence: rage.tools exe-ghidra-medium
---
## _PRINTSTRING

```c
// 0x5B0F1F5A271C2DD5
void _PRINTSTRING(const char* text);
```

## Parameters
* **text**:

## Research
```json
{
 "rva": "0x03CCFDD0",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Writes the string with \"%s;\" into the debug print stream; follows PRINTVECTOR"
}
```

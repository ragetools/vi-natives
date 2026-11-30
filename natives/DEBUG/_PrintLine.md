---
ns: DEBUG
aliases: ["_0xAA05BD7BCC3E29C1"]
confidence: rage.tools exe-ghidra-medium
---
## _PRINT_LINE

```c
// 0xAA05BD7BCC3E29C1
void _PRINT_LINE(const char* text);
```

## Parameters
* **text**:

## Research
```json
{
 "rva": "0x03CCFAF0",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Formats the string with \"%s\\n\" into the debug print stream at 0x147450d20 shared with PRINTINT/PRINTBOOL/PRINTFLOAT"
}
```

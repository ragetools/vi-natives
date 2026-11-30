---
ns: DEBUG
aliases: ["PRINTBOOL"]
confidence: rage.tools exe-ghidra-medium
---
## _PRINTBOOL

```c
// 0x62632AEC5980F4FC
void _PRINTBOOL(BOOL value);
```

## Parameters
* **value**:

## Research
```json
{
 "rva": "0x03CCFC80",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Converts the cell to bool and writes it with \"%d;\" into the debug print stream; between the other PRINT* handlers"
}
```

---
ns: DEBUG
aliases: ["_0x11529EB50F2ABA3E"]
confidence: rage.tools exe-ghidra-medium
---
## _PRINT_NEWLINE

```c
// 0x11529EB50F2ABA3E
void _PRINT_NEWLINE();
```

## Research
```json
{
 "rva": "0x03CCFC40",
 "calls": 0,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "Writes the fixed string \"\\n\" into the debug print stream (GTA V PRINTNL behaviour; PRINTNL itself cannot sort before PRINTINT)"
}
```

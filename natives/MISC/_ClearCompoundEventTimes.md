---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_COMPOUND_EVENT_TIMES

```c
// 0xD0D6F56EB6EA0DB8
void _CLEAR_COMPOUND_EVENT_TIMES(int compound, int key);
```

## Parameters
* **compound**:
* **key**:

## Research
```json
{
 "rva": "0x03C060B0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(compound, key): removes every 16-byte record matching (compound, key) from the global list 0x147bd1c60. Scripts call it for keys like \"checkpoints\" and \"robbery\" right after _WRITE_TERRITORY_EVENT_TIME. | third blind reading agrees: _CLEAR_COMPOUND_TERRITORY_EVENT"
}
```

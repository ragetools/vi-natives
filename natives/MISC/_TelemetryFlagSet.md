---
ns: MISC
aliases: ["_TELEMETRY_SET_FLAG"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TELEMETRY_FLAG_SET

```c
// 0xD6AF14D882D375C4
void _TELEMETRY_FLAG_SET(Hash flag, BOOL toggle);
```

## Parameters
* **flag**:
* **toggle**:

## Research
```json
{
 "rva": "0x044CADE0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "1444d4780 switches over a dozen hashes (0x0911D15F, 0x34E8D588, 0x70C2484F...) to one bit and ORs it into session bitfields DAT_1476cfb5c/cfb50 only when the bool is true; scripts pass 0x0911D15F,1 | third blind reading agrees: _TELEMETRY_MOVE_SET_FLAG"
}
```

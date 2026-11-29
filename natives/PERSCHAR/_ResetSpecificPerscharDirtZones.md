---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _RESET_SPECIFIC_PERSCHAR_DIRT_ZONES

```c
// 0x4A36708A59FA5270
void _RESET_SPECIFIC_PERSCHAR_DIRT_ZONES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8FA80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(perschar hash, zone hash array) -> void: 143e97300 copies the non-zero hashes of the script array (count +8, stride +0x10, data +0x28) and calls 1427c96d0(perschar, list), the routine _RESET_PERSCHAR_DIRT runs with the default list; scripts pass {0xA40C2AD1 headzone, 0xBA9DBD81}; sorts directly after the single-zone 0x1BEB"
}
```

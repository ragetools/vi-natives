---
ns: MISC
aliases: ["_FORCE_LIGHTNING_FLASH_AT_COORDS"]
confidence: rage.tools exe-ghidra-medium
---
## _FORCE_LIGHTNING_STRIKE_AT_COORDS

```c
// 0x2E86A683986BCAC8
void _FORCE_LIGHTNING_STRIKE_AT_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E84760",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Vector3 arg passed to weather code shared with FORCE_LIGHTNING_FLASH (0x143387990); scripts call it right after FORCE_LIGHTNING_FLASH and on a 'lightningstrike' event with a position; FLASH_AT_COORDS would sort before FORCE_LIGHTNING_FLASH (prefix rule), STRIKE sorts after it"
}
```

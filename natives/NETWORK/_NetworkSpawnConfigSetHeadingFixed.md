---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_SET_HEADING_FIXED

```c
// 0x0434E92F06C192B2
void _NETWORK_SPAWN_CONFIG_SET_HEADING_FIXED(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15910",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(float) -> target +0x28160 reset to type 5 (145118560) and the float stored at +0x281a0, the slot the entity and coords setters fill with -1; the script sets it when its heading field is non-zero"
}
```

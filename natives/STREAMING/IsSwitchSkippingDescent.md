---
ns: STREAMING
confidence: rage.tools exe-behaviour+list
---
## IS_SWITCH_SKIPPING_DESCENT

```c
// 0xA927CEBDEDC50CFB
BOOL IS_SWITCH_SKIPPING_DESCENT();
```

## Return value

## Research
```json
{
 "rva": "0x04460440",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: switch active and type DAT_1476d4a40 != 3 (short) then 14265c110; GTA V's body exactly (active && type != SHORT && skipping descent); in order between 7E8A and 2DDE"
}
```

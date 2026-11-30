---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_ITEM_PARENT_KEY

```c
// 0xE3D22B2FE484F784
int _GET_ITEM_PARENT_KEY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83CB0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_ITEM_PARENT_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Sorted item table DAT_14a922f18 (key +0x20), when loaded returns def+0x10 -> +0xC converted by 140019da0, else -1; shared feeds the result to a 'sell_shop_default' price lookup."
}
```

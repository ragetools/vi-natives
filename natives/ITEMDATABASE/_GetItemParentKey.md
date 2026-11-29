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
 "estimate_evidence": "confidence:low: item key -> item key: sorted table DAT_14a922f18 (by +0x20), when loaded (+0x19) def +0x10 -> +0xC converted by 140019da0, -1 otherwise; shared passes the result to a 0x30AA1CF3 lookup; between 0x84DF289BC5755C43 and 0x3B68CCEB6494CEB8 (same item-table family)"
}
```

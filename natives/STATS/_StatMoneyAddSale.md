---
ns: STATS
aliases: ["_STAT_LOG_EVENT_VALUE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _STAT_MONEY_ADD_SALE

```c
// 0x76964E85722C83E5
void _STAT_MONEY_ADD_SALE(Hash stat, int64 amount);
```

## Parameters
* **stat**:
* **amount**:

## Research
```json
{
 "rva": "0x04464210",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Hash plus 64-bit amount posted to the stat queue; the same 0x9858A1A4 hash used with a sell_shop_default price. | third blind reading agrees: _STAT_LOG_MONEY_FROM_SALE"
}
```

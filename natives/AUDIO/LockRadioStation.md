---
ns: AUDIO
confidence: rage.tools exe-behaviour+list-signature-differs
---
## LOCK_RADIO_STATION

```c
// 0x4F4A39ADD16BF546
void LOCK_RADIO_STATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF6DC0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(station hash) -> station+0x360 -> 142460ab0(obj, 1) sets flag 0x4 at +1 (and marks DAT_14ab5cdf8+0x978); 0xEE3CB3E2D33ED8E3 passes 0 to the same function and clears it (unlock); scripts call 4F4A / EE3C over the same station list; GTA VI dropped GTA V's bool (1 cell)"
}
```

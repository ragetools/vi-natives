---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_OUTFIT_COLLECTION

```c
// 0xF3C87E2F9F2FF6B1
int _REQUEST_OUTFIT_COLLECTION();
```

## Return value

## Research
```json
{
 "rva": "0x03E8F4A0",
 "calls": 150,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> handle: FUN_141ad8d40(out, &, 6) takes a free 0x80-byte slot of the collection pool (DAT_1478a34d4) with type 6 and returns (generation << 16) | index; scripts then fill it (0x01905CE10F8F2159(ped, h), 0x702229C7017811F7(h, item)) and store it on a perschar (0xFE3B247C095DE5E5); between REPORT_POLICE_SPOTTED_PLAYER and RESET_PLAYER_ARREST_STATE"
}
```

---
ns: HUD
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_MESSAGE_REQUEST_STATUS

```c
// 0x333B03B7D4BE2E66
int _GET_MESSAGE_REQUEST_STATUS(int type, int requestId);
```

## Parameters
* **type**:
* **requestId**:

## Return value

## Research
```json
{
 "rva": "0x044BF050",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_1413905e0(type, id): per-type counters +0x250/+0x288 of the manager shared with SET_BLIP_PRIORITY/_REGISTER_UI_MESSAGE_CALLBACK; returns 6 (not yet issued), 4 (done) or 0 (pending); scripts skip the release call when 6. | third blind reading agrees: _GET_MESSAGE_REQUEST_STATUS"
}
```

---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHOICE_FROM_INDEX

```c
// 0xCA41C9B9C49CCCF3
int _GET_PLAYER_CHOICE_FROM_INDEX(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04500F70",
 "calls": 190,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CHOICE_FROM_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group, index) -> child handle +0x248 after bounds check against +0xFC (FUN_144517120); scripts pass 0; noun unsettled, same bracket as 0xE6BE/0xBBCC"
}
```

---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_ACTIVE_PLAYER_ENTRIES

```c
// 0x70FC2BB90F213B00
void _CLEAR_ACTIVE_PLAYER_ENTRIES(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FCF20",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_ACTIVE_PLAYER_ENTRIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int list 0/1): local player ped +0x1090 component (the one 0xD53B fills): 1 runs FUN_145a6dee0 over the 0xC0-byte entries of +0x360, 0 runs FUN_145a6dd20 over +0x30, each entry through FUN_145a6dd90; scripts call (0) then (1); entry noun guessed"
}
```

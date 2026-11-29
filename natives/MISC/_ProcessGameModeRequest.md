---
ns: MISC
confidence: rage.tools estimate low
---
## _PROCESS_GAME_MODE_REQUEST

```c
// 0x505C1435D0F8B556
unsigned int _PROCESS_GAME_MODE_REQUEST(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0FE80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_PROCESS_GAME_MODE_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mode hash, byte) -> state: 142afc890(DAT_14aae3b70, hash, byte, 0): same/0 hash keeps the current mode +0x40, else looks it up (142afca30) and switches config (142afcae0, copies +0xb8.. to +0x128..); updates the state machine +0x70/+0x74/+0x7c and returns 0..3 (0x31B22B23 is refused with a trap); the shared update callback maps 0/1 -> 3, 2/3 -> 2, 4 -> 255; noun guessed"
}
```

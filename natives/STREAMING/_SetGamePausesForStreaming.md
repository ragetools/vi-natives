---
ns: STREAMING
confidence: rage.tools estimate low
---
## _SET_GAME_PAUSES_FOR_STREAMING

```c
// 0x576D3C5F2CD8CAE0
void _SET_GAME_PAUSES_FOR_STREAMING(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04462080",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_SET_GAME_PAUSES_FOR_STREAMING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): 140caca90 enables or disables the switchable group at 0x1478b27e0 by hash 0xDB437AC6 (1404509f0 / 1403888b0, current state 1458e78c0); gamemodes sets it from mask bit 2 together with 0xA537 (bit 4); wording from the model estimate only because it sorts here, the group's meaning is unknown"
}
```

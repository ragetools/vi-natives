---
ns: MISC
confidence: rage.tools estimate low
---
## _MARK_GAME_MODE_FOR_EXIT

```c
// 0x669E392E14195EE9
void _MARK_GAME_MODE_FOR_EXIT();
```

## Research
```json
{
 "rva": "0x03C0F620",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_MARK_GAME_MODE_FOR_EXIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 145b78330 -> 141d8f720(DAT_14aae3b70): if the current mode +0x40 is the default 0x31B22B23 posts 8 else posts 6 and sets +0x1a4, then sets state +0x74 = 3 (+0x70 keeps the previous); called once in shared right after 0x4CEE(0xFBE9E8BC, 0, 21) in a mode state machine; verb guessed"
}
```

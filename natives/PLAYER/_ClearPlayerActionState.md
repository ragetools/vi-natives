---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_ACTION_STATE

```c
// 0xEE562930C77C6B6D
void _CLEAR_PLAYER_ACTION_STATE();
```

## Research
```json
{
 "rva": "0x044FD7C0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_ACTION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> FUN_14451b690: FUN_140040480 finds the active player action named 0x047008ED in library +0xB0 (count +0xAC, name +0x24) and FUN_1436f7070 zeroes its u16 +0x981; scripts choose it or 0xFCD4AB663A57F260 on one flag at cleanup; hash unresolved"
}
```

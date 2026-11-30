---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-medium
---
## _SAVEGAME_HAS_PERSCHAR_LOADED

```c
// 0x81AEDAEBE1CCA948
BOOL _SAVEGAME_HAS_PERSCHAR_LOADED(int characterHash);
```

## Parameters
* **characterHash**:

## Return value

## Research
```json
{
 "rva": "0x04461CC0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Binary-searches the perschar table 1478aba10 (0x948-byte records keyed by hash) and returns byte +0x28; scripts test it for player_jason/player_lucia within a 5 s timeout",
 "estimate": "PERSCHAR::_SAVEGAME_HAS_PERSCHAR_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash) -> bool: 141c69b70 binary-searches perschar table 1478aba10 and returns record byte +0x28, the flag 0xB776 waits for; scripts test it for the current and the other player character (0x072B3FF4 / 0xD058819F) before continuing"
}
```

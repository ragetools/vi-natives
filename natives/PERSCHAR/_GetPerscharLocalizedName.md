---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-medium
---
## _GET_PERSCHAR_LOCALIZED_NAME

```c
// 0x3879AA499D7513C7
Any _GET_PERSCHAR_LOCALIZED_NAME(Hash perscharHash);
```

## Parameters
* **perscharHash**:

## Return value

## Research
```json
{
 "rva": "0x04BCDEE0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Perschar info record by hash, returns 64-bit text label +0xb0; scripts return it as a character's name (e.g. Hash(\"nicole\")), else fall back to a fixed label.",
 "estimate": "PERSCHAR::_GET_PERSCHAR_LOCALIZED_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar info hash -> record +0xb0 (64-bit text label); scripts return it as the character name once _GET_HAS_PLAYER_DISCOVERED_CHARACTER_NAME_SP is true, else label 0xDD3123E9A099360A; sorts between _GET_PERSCHAR_INFO_HASH and _GET_PERSCHAR_MODEL_NAME"
}
```

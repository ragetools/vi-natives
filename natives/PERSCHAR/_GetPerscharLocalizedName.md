---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _GET_PERSCHAR_LOCALIZED_NAME

```c
// 0x3879AA499D7513C7
Any _GET_PERSCHAR_LOCALIZED_NAME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDEE0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_GET_PERSCHAR_LOCALIZED_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar info hash -> record +0xb0 (64-bit text label); scripts return it as the character name once _GET_HAS_PLAYER_DISCOVERED_CHARACTER_NAME_SP is true, else label 0xDD3123E9A099360A; sorts between _GET_PERSCHAR_INFO_HASH and _GET_PERSCHAR_MODEL_NAME"
}
```

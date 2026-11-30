---
ns: STREAMING
confidence: rage.tools estimate low
---
## _STREAMING_PRESET_GET_CHARACTER_TEXTURE

```c
// 0x85F32F00ECA27047
Any _STREAMING_PRESET_GET_CHARACTER_TEXTURE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C17690",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "STREAMING::_STREAMING_PRESET_GET_CHARACTER_TEXTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "143c22540: map DAT_147666a28 keyed by _GET_PERSCHAR_NAME hash returns entry +0x70 when +0x80 is set, else 0; story000 fetches it for player_jason/player_lucia into databinding"
}
```

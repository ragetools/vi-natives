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
 "estimate_evidence": "confidence:low: (character name hash from _GET_PERSCHAR_NAME) -> 14261a040: map DAT_147666a28 (0x910-byte groups) entry +0x70 qword when +0x80 is set, else 0; story000 writes the result to a databinding field typed 0xA6700457 for player_jason / player_lucia; a render handle of the character is a guess"
}
```

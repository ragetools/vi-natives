---
ns: MISC
aliases: ["GET_NUM_CHARACTERS_IN_STRING"]
confidence: rage.tools estimate low
---
## _GET_NONFINAL_HASH_FROM_STRING

```c
// 0xB89BD7319094ADD8
Any _GET_NONFINAL_HASH_FROM_STRING(const char* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86860",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_NONFINAL_HASH_FROM_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "string -> shared hasher (also GET_HASH_KEY) with hash namespace index 1, 64-bit result; native.cs helpers build a HashString from a non-empty string. Namespace word is a guess fitted to the window after GET_NEXT_WEATHER_TYPE_HASH_NAME."
}
```

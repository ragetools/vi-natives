---
ns: SOCIALCLUB
aliases: ["STOP_ALL_SCRIPT_SHAKES"]
confidence: rage.tools estimate low
---
## _START_SC_DEEPLINK

```c
// 0x0AA7656EB23C0C68
void _START_SC_DEEPLINK();
```

## Research
```json
{
 "rva": "0x03CD9150",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SOCIALCLUB::_START_SC_DEEPLINK",
 "estimate_confidence": "low",
 "estimate_evidence": "(): builds a param map (keys 0x68155c83, 0x2b57c86d) and posts request 0x5b5eeffe through 0x142931c20 on the deeplink/inbox manager shared with _SC_INBOX_MESSAGE_* natives; gamemodes calls it when an item id is 0xFABAC191."
}
```

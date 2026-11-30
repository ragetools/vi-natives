---
ns: GRAPHICS
aliases: ["_GET_VIEWABLE_PHOTO_ID"]
confidence: rage.tools estimate low
---
## _GET_USER_PHOTO_ID

```c
// 0xC271766EB1B0A56E
int _GET_USER_PHOTO_ID();
```

## Return value

## Research
```json
{
 "rva": "0x03C0CB40",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_USER_PHOTO_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> id of the first photo in list DAT_1478cce70 (count DAT_1478cdb80) whose owner matches the current character (or any); 0 when none. Shares the photo gallery engine functions; callers bail out when it is 0."
}
```

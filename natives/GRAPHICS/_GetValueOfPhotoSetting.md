---
ns: GRAPHICS
aliases: ["_0x8DF6C5F2C685DE34"]
confidence: rage.tools estimate low
---
## _GET_VALUE_OF_PHOTO_SETTING

```c
// 0x8DF6C5F2C685DE34
int _GET_VALUE_OF_PHOTO_SETTING(int index);
```

## Parameters
* **index**:

## Return value

## Research
```json
{
 "rva": "0x03C0CC30",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_VALUE_OF_PHOTO_SETTING",
 "estimate_confidence": "low",
 "estimate_evidence": "Index 0/1 reads an override value (flag+value pair) from the object behind the function 12 photo natives share (SAVE_HIGH_QUALITY_PHOTO), else a default from config; other indices return 0"
}
```

---
ns: MISC
aliases: ["_IS_WEATHER_TYPE_FROZEN"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_WEATHER_TYPE_OVERRIDDEN

```c
// 0x9E97248D209BAC99
BOOL _IS_WEATHER_TYPE_OVERRIDDEN();
```

## Return value

## Research
```json
{
 "rva": "0x03E8C8E0",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> global int 0x14ab461b0 != -1 (an override slot). Scripts read it next to _GET/_SET_WEATHER_TYPE_FROZEN and only call SET_WEATHER_TYPE / store prev weather when it is false; a separate state from frozen. | third blind reading agrees: _IS_WEATHER_OVERRIDDEN"
}
```

---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _IS_OEM_CONSOLE_MODE

```c
// 0x7A98585A5E66D0D9
BOOL _IS_OEM_CONSOLE_MODE();
```

## Return value

## Research
```json
{
 "rva": "0x03E8C040",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Caches once whether registry value HKLM\\Software\\Microsoft\\Windows NT\\CurrentVersion\\OEM ConsoleMode (read by 1455deb88) equals 6; a telemetry script stores it beside IS_FIRST_PERSON_CAMERA_ACTIVE; a console-model check, words invented to sort between IS_META_PED_USING_COMPONENT and _IS_PED_WEARING_ITEM_WITH_TAG"
}
```

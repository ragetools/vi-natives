---
ns: HUD
confidence: verified-medium
---
## _UI_PROMPT_IS_VALID

```c
// 0x22EA7656CB8B9604
BOOL _UI_PROMPT_IS_VALID(Prompt prompt);
```

Returns true if `prompt` refers to a live UI prompt handle, or false for `0` or a deleted prompt.

Tested in the game on build 1.0.2.1 from a script fiber:
- `_UI_PROMPT_IS_VALID(0)` returned `false`.
- Returned `true` immediately after `_UI_PROMPT_REGISTER_BEGIN` (e.g. handle `75530`, `163843`) and remained `true` after `_UI_PROMPT_END_REGISTRATION`.
- Returned `false` immediately after `_UI_PROMPT_DELETE(prompt)`.

## Parameters
* **prompt**: Prompt handle to check.

## Return value
`true` if the prompt exists, `false` otherwise.

## Examples
Delete a prompt only if it is still valid

```cpp
if (HUD::_UI_PROMPT_IS_VALID(prompt)) {
    HUD::_UI_PROMPT_DELETE(prompt);
}
```

## Research
```json
{
 "rva": "0x0450B100",
 "calls": 507,
 "arg_cells": 1,
 "return_cells": 1
}
```
